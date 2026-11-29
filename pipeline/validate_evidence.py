from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

from graph_rules import ENTITY_ALIASES


BASE_DIR = Path(__file__).resolve().parent.parent
CORPUS_DIR = BASE_DIR / "corpus"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
DEFAULT_EDGES = OUTPUT_DIR / "cleaned_aggregated_edges.csv"
DEFAULT_OUTPUT = OUTPUT_DIR / "edge_validation.csv"
CORPUS_ALIASES = {
    "Becoming_India": "Aniket Alam - Becoming India",
    "Ladakh": "Janet Rizvi - Ladakh",
    "Rupshu": "salttrade_rupshutrek_ahmed",
    "Traders_in_Highland_Nepal": "Himalayan-Traders-Life-In-Highland-Nepal",
}

STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "by",
    "for",
    "from",
    "her",
    "his",
    "in",
    "into",
    "is",
    "of",
    "on",
    "or",
    "our",
    "than",
    "that",
    "the",
    "their",
    "these",
    "this",
    "those",
    "to",
    "was",
    "were",
    "with",
}


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip()).lower()


def word_norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (text or "").lower())).strip()


def terms(text: str) -> list[str]:
    return [word for word in word_norm(text).split() if len(word) > 2 and word not in STOPWORDS]


def variants(text: str) -> list[str]:
    text = norm(text)
    return [text, *(alias for alias, canonical in ENTITY_ALIASES.items() if canonical == text)]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def corpus_windows(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.strip()) > 30]
    windows = sentences + [" ".join(sentences[i : i + 2]) for i in range(max(0, len(sentences) - 1))]
    return [norm(window) for window in windows if len(window) <= 900]


def load_corpus(books: set[str]) -> dict[str, dict[str, object]]:
    corpus = {}
    for book in sorted(books):
        path = CORPUS_DIR / f"{book}.txt"
        if not path.exists():
            path = CORPUS_DIR / f"{CORPUS_ALIASES.get(book, book)}.txt"
        if not path.exists():
            continue
        raw = path.read_text(encoding="utf-8", errors="ignore")
        corpus[book] = {"text": norm(raw), "windows": corpus_windows(raw), "path": str(path.relative_to(BASE_DIR))}
    return corpus


def evidence_found(row: dict[str, str], corpus: dict[str, dict[str, object]]) -> bool:
    evidence = row.get("Evidence", "")
    snippets = [snippet.strip() for snippet in evidence.split("|") if snippet.strip()]
    if not snippets:
        return False
    cleaned_snippets = [norm(snippet) for snippet in snippets]
    for book in row.get("Books", "").split("|"):
        text = corpus.get(book.strip(), {}).get("text", "")
        if text and any(snippet and snippet in text for snippet in cleaned_snippets):
            return True
    shortened = [
        norm(part)
        for snippet in snippets
        for part in re.split(r"\.\.\.+|…", snippet)
        if len(norm(part)) >= 35
    ]
    for book in row.get("Books", "").split("|"):
        text = corpus.get(book.strip(), {}).get("text", "")
        if text and any(part in text for part in shortened):
            return True
    return False


def phrase_pair_found(row: dict[str, str], corpus: dict[str, dict[str, object]]) -> bool:
    sources, targets = variants(row.get("Source", "")), variants(row.get("Target", ""))
    if not sources[0] or not targets[0]:
        return False
    for book in row.get("Books", "").split("|"):
        for window in corpus.get(book.strip(), {}).get("windows", []):
            if any(source in window for source in sources) and any(target in window for target in targets):
                return True
    return False


def term_pair_found(row: dict[str, str], corpus: dict[str, dict[str, object]]) -> bool:
    source_variants, target_variants = [terms(item) for item in variants(row.get("Source", ""))], [terms(item) for item in variants(row.get("Target", ""))]
    if not source_variants[0] or not target_variants[0]:
        return False
    for book in row.get("Books", "").split("|"):
        for window in corpus.get(book.strip(), {}).get("windows", []):
            if any(sum(term in window for term in source_terms) / len(source_terms) >= 0.6 for source_terms in source_variants if source_terms) and any(
                sum(term in window for term in target_terms) / len(target_terms) >= 0.6 for target_terms in target_variants if target_terms
            ):
                return True
    return False


def validation_category(row: dict[str, str], corpus: dict[str, dict[str, object]]) -> str:
    if row.get("OriginalEdges"):
        # Validate original assertions so shorter canonical labels cannot upgrade evidence.
        categories = {validation_category(original, corpus) for original in json.loads(row["OriginalEdges"])}
        return next((category for category in ("Validated", "Probable") if category in categories), "Missing")
    if row.get("ReferenceValidationCategory") in {"Validated", "Probable", "Missing"}:
        return row["ReferenceValidationCategory"]
    if evidence_found(row, corpus) or phrase_pair_found(row, corpus):
        return "Validated"
    if term_pair_found(row, corpus):
        return "Probable"
    return "Missing"


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    fields = [key for key in rows[0] if key != "ValidationCategory"] + ["ValidationCategory"]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def self_check() -> None:
    text = "Rupshu produces salt from the lake. Ladakh wool trade grows across the mountain market."
    corpus = {"Book": {"text": norm(text), "windows": corpus_windows(text)}}
    assert validation_category({"Source": "Rupshu", "Target": "salt", "Evidence": "Rupshu produces salt.", "Books": "Book"}, corpus) == "Validated"
    assert validation_category({"Source": "Ladakh wool", "Target": "trade", "Evidence": "", "Books": "Book"}, corpus) == "Validated"
    assert validation_category({"Source": "Ladakh wool cloth", "Target": "trade market goods", "Evidence": "", "Books": "Book"}, corpus) == "Probable"
    alias_text = "The Gumma salt works supplied the district through the old route."
    assert validation_category({"Source": "guma", "Target": "salt", "Evidence": "", "Books": "Book"}, {"Book": {"text": norm(alias_text), "windows": corpus_windows(alias_text)}}) == "Validated"
    assert validation_category({"Source": "tea", "Target": "tax", "Evidence": "", "Books": "Book"}, corpus) == "Missing"
    assert validation_category({"Source": "salt", "Target": "Rupshu", "OriginalEdges": json.dumps([
        {"Source": "nonexistent salt phrase", "Target": "nonexistent place", "Books": "Book"}
    ])}, corpus) == "Missing"


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify graph edges as Validated, Probable, or Missing.")
    parser.add_argument("--edges", type=Path, default=DEFAULT_EDGES)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_check()
        print("self-test passed")
        return

    rows = read_csv(args.edges)
    books = {book.strip() for row in rows for book in row.get("Books", "").split("|") if book.strip()}
    corpus = load_corpus(books)
    for row in rows:
        row["ValidationCategory"] = validation_category(row, corpus)
        weights = Counter()
        if row.get("OriginalEdges"):
            originals = json.loads(row["OriginalEdges"])
            for original in originals:
                original["ValidationCategory"] = validation_category(original, corpus)
                weights[original["ValidationCategory"]] += float(original.get("Weight") or 1)
            row["OriginalEdges"] = json.dumps(originals, ensure_ascii=False)
        else:
            weights[row["ValidationCategory"]] = float(row.get("Weight") or 1)
        row["ValidationWeights"] = json.dumps(weights, sort_keys=True)
    write_csv(args.output, rows)

    counts = Counter(row["ValidationCategory"] for row in rows)
    print(f"Wrote {args.output}")
    print(f"Validated: {counts['Validated']}")
    print(f"Probable: {counts['Probable']}")
    print(f"Missing: {counts['Missing']}")


if __name__ == "__main__":
    main()
