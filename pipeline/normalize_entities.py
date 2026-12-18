"""Reviewed entity normalization, with exhaustive inventories and original assertions."""
from __future__ import annotations

import csv
import difflib
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

# Lexical equivalents; additional analytical groupings are explicit in the rule table.
ALIASES = {
    "camel": "camels", "horse": "horses", "goat": "goats", "mule": "mules",
    "yaks": "yak", "grains": "grain",
    "pashm, or 'cashmere": "pashm",
    "salt from the lake": "salt", "salt from the lakes": "salt",
    "salt in the lake": "salt", "salt from the lakes in trucks": "salt",
    "salt from this place": "salt",
}
COMMODITIES = set("salt|camels|horses|goats|mules|sheep|yak|cattle|barley|buckwheat|oats|grain|food grains|tea|rice|wool|pashm|butter|milk|meat|cloth|wood|vegetables|sugar|spices|walnuts|apricots|white radish|wooden wares|other basic necessities|blankets|sweaters|mufflers|other woolen goods|cotton cloth|shoes|oil|soap|cigarettes|various household goods|a few other commodities|chinese porcelain cups|knives|tobacco|home-brewed beer|fuel|livestock|corn|millet|turnips|other vegetables|tibetan salt|indian salt|rock salt|himalayan salt|refined salt|tibetan wool|woollen cloth".split("|"))
COMMODITIES.update("boat|clothes|yak-dung|unrefined sugar|woolen goods|beds|warm clothes|provisions|dairy produce|cows".split("|"))
SALT_VARIETIES = {"tibetan salt", "indian salt", "rock salt", "himalayan salt", "refined salt"}
SCENARIOS = ("legacy", "aliases", "normalized", "pooled_salt")
RULES_PATH = Path(__file__).with_name("entity_normalization_rules.csv")


def lexical_key(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).translate(str.maketrans({"’": "'", "‘": "'", "–": "-", "—": "-"}))
    return re.sub(r"\s+", " ", value.strip().lower()).strip(" .,/\\\"'")


def load_rules(path: Path) -> tuple[dict, dict]:
    decisions, types = {}, {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            alias = lexical_key(row["Alias"])
            target = lexical_key(row["CanonicalEntities"])
            if None in row or not alias or not target or "|" in target or not row["Reason"] or row["Action"] not in {"merge", "keep", "review"}:
                raise ValueError(f"Invalid normalization decision: {row}")
            if alias in decisions:
                raise ValueError(f"Duplicate normalization decision: {alias}")
            if row["Type"] not in {"PERSON", "GROUP", "LOCATION", "COMMODITY", "CONCEPT"}:
                raise ValueError(f"Invalid entity type for {alias}")
            decisions[alias] = {**row, "CanonicalEntities": target}
            if row["Action"] != "review":
                if target in types and types[target] != row["Type"]:
                    raise ValueError(f"Conflicting entity types for {target}")
                types[target] = row["Type"]
    return decisions, types


DECISIONS, CANONICAL_TYPES = load_rules(RULES_PATH)
ALIASES.update({alias: row["CanonicalEntities"] for alias, row in DECISIONS.items() if row["Action"] == "merge"})

# Counts identify mentions rather than extra commodity classes.
ANIMAL_COUNT = re.compile(r"^(?:(?:\d[\d,]*|one|two|three|four|five|six|seven|eight|nine|ten|hundreds|thousands)(?: and thousands)?(?: of)? )?(?:young )?(camels?|horses?|goats?|mules?|sheep|yaks?|cows|cattle)$")
LEGACY_WARNINGS = {
    "villagers": "Pre-existing cleaner maps villagers to village (people to place); review the original extraction",
    "rupshupa": "Pre-existing cleaner maps Rupshupa to Rupshu (people to place); review the original extraction",
    "salt from tso kar lake": "Pre-existing cleaner maps commodity wording to Tso Kar (a place); review the original extraction",
    "salt trade": "Pre-existing cleaner collapses an activity into a commodity; review relation granularity",
    "salt-trade": "Pre-existing cleaner collapses an activity into a commodity; review relation granularity",
}


def canonical(value: str) -> str:
    value = lexical_key(value)
    bare = re.sub(r"^(?:the|a|an) ", "", value)
    if bare in COMMODITIES or bare in ALIASES or ANIMAL_COUNT.fullmatch(bare):
        value = bare
    count = ANIMAL_COUNT.fullmatch(value)
    if count:
        value = count[1]
    seen = set()
    while value in ALIASES:
        if value in seen:
            raise ValueError(f"Alias cycle at {value}")
        seen.add(value)
        value = ALIASES[value]
    return value


def normalize_entity(value: str, scenario: str = "normalized") -> list[str]:
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown normalization scenario: {scenario}")
    if scenario == "legacy":
        return [value]
    value = canonical(value)
    parts = [value]
    if scenario != "aliases":
        # shortcut: split only explicit AND lists of known commodities; review other phrases manually.
        candidates = [canonical(part) for part in re.split(r",\s*(?:and\s+)?|\s+and\s+", value)]
        if len(candidates) > 1 and all(part in COMMODITIES for part in candidates):
            parts = candidates
    if scenario == "pooled_salt":
        parts = ["salt" if part in SALT_VARIETIES else part for part in parts]
    return list(dict.fromkeys(parts))


def normalize_rows(rows: list[dict], scenario: str = "normalized") -> list[dict]:
    """Keep each original assertion separate until the graph builder aggregates it."""
    if scenario == "legacy":
        return [dict(row) for row in rows]
    result = []
    for row in rows:
        sources = normalize_entity(row["Source"], scenario)
        targets = normalize_entity(row["Target"], scenario)
        for source in sources:
            for target in targets:
                if source == target:
                    continue
                result.append({**row, "Source": source, "Target": target,
                               "SourceType": CANONICAL_TYPES.get(source, "COMMODITY" if source in COMMODITIES else row.get("SourceType", "CONCEPT")),
                               "TargetType": CANONICAL_TYPES.get(target, "COMMODITY" if target in COMMODITIES else row.get("TargetType", "CONCEPT"))})
    return result


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def candidate_key(value: str) -> str:
    value = re.sub(r"^(?:the|a|an) ", "", lexical_key(value))
    words = re.findall(r"[a-z0-9]+", value.replace("labour", "labor").replace("woollen", "woolen"))
    return " ".join(word[:-1] if word.endswith("s") and not word.endswith(("ss", "is", "us")) else word for word in words)


def entity_inventory(baseline: list[dict], normalized: dict, classify) -> list[dict]:
    records = {}
    emitted = {node for key in normalized for node in (key[0], key[2])}
    for original in baseline:
        for endpoint, raw_key in (("Source", "RawSources"), ("Target", "RawTargets")):
            label = original[endpoint]
            for node in dict.fromkeys([label, *normalize_entity(label)]):
                item = records.setdefault(node, {"books": set(), "raw": set(), "evidence": set(), "baseline": False})
                item["books"].update(original["Books"].split("|"))
                item["raw"].update(original[raw_key].split("|"))
                if original["Evidence"]:
                    item["evidence"].add(original["Evidence"])
                item["baseline"] |= node == label
    names = sorted(records)
    groups = defaultdict(set)
    for name in names:
        groups[candidate_key(name)].add(name)
    result = []
    for name in names:
        item = records[name]
        parts = normalize_entity(name)
        decision = DECISIONS.get(lexical_key(name))
        candidates = groups[candidate_key(name)] - {name}
        candidates |= {match for match in difflib.get_close_matches(name, names, n=5, cutoff=.88)
                       if match != name and abs(len(match.split()) - len(name.split())) <= 1}
        unresolved = {match for match in candidates if normalize_entity(match) != parts}
        if parts != [name]:
            action = "split" if len(parts) > 1 else "merge"
            reason = decision["Reason"] if decision else "Reviewed lexical rule, commodity count/age modifier, or explicit AND-list splitting"
        elif decision:
            action = decision["Action"]
            reason = decision["Reason"]
        elif unresolved:
            action, reason = "review", "Possible alias or related subtype; lexical similarity is insufficient to merge"
        elif re.search(r"\b(and|or)\b|,", name) or len(name.split()) > 7:
            action, reason = "review", "Unresolved list, descriptive clause or OCR span; inspect the source before changing relation granularity"
        elif name in {"people", "population", "traders", "officials", "country", "state", "villages", "village", "place", "district"}:
            action, reason = "review", "Generic referent has no unique source-specific identity"
        else:
            action, reason = "no_alias_candidate", "No equivalent identified in the exhaustive node list; this is not independent historical validation"
        warnings = [warning for raw, warning in LEGACY_WARNINGS.items() if raw in {lexical_key(mention) for mention in item["raw"]}]
        if warnings:
            action, reason = "review", reason + "; " + "; ".join(warnings)
        result.append({"Entity": name, "OriginalType": classify(name), "CanonicalEntities": "|".join(parts),
                       "CanonicalTypes": "|".join(CANONICAL_TYPES.get(part, classify(part)) for part in parts),
                       "Decision": action, "Reason": reason, "CandidateEntities": "|".join(sorted(candidates)),
                       "InBaseline": item["baseline"], "InNormalizedGraph": name in emitted,
                       "Books": "|".join(sorted(item["books"])), "Evidence": "|".join(sorted(item["evidence"])),
                       "RawMentions": "|".join(sorted(item["raw"]))})
    assert emitted <= {entry["Entity"] for entry in result}
    assert all(normalize_entity(node) == [node] for node in emitted), "Normalization is not idempotent"
    return result


def normalize_edges(edge_rows: dict, classify, output: Path) -> dict:
    from validate_evidence import load_corpus, norm

    corpus = load_corpus({book for item in edge_rows.values() for book in item["books"]})
    reference_path = output / "normalization_reference_validation.csv"
    reference_fields = ("Source", "Target", "MappedRelation", "Books", "Evidence")
    reference = {}
    if reference_path.exists():
        with reference_path.open(newline="", encoding="utf-8") as f:
            reference = {tuple(row[field] for field in reference_fields): row for row in csv.DictReader(f)}
    baseline = []
    normalized = {}
    audit = []
    for (source, relation, target), item in sorted(edge_rows.items()):
        original = {"Source": source, "Target": target, "MappedRelation": relation,
                    "Weight": item["weight"], "Confidence": item["confidence"],
                    "SourceType": classify(source), "TargetType": classify(target),
                    "Books": "|".join(sorted(item["books"])), "Evidence": "|".join(sorted(item["evidence"])),
                    "RawSources": "|".join(sorted(item["raw_sources"])),
                    "RawTargets": "|".join(sorted(item["raw_targets"]))}
        previous = reference.get(tuple(original[field] for field in reference_fields))
        original["ReferenceValidationCategory"] = (
            previous["ValidationCategory"] if previous and float(previous["Weight"]) == original["Weight"] else ""
        )
        baseline.append(original)
        changed = normalize_rows([original])
        for endpoint in ("Source", "Target"):
            label = original[endpoint]
            parts = normalize_entity(label)
            entry = {"Entity": label, "CanonicalEntities": "|".join(parts),
                     "Action": "split" if len(parts) > 1 else "alias",
                     "Books": original["Books"], "Evidence": original["Evidence"],
                     "RawMentions": original["RawSources" if endpoint == "Source" else "RawTargets"]}
            if parts != [label]:
                audit.append(entry)
        if not changed:
            audit.append({"Entity": f"{source} -> {target}", "CanonicalEntities": "|".join(normalize_entity(source)),
                          "Action": "self-loop omitted", "Books": original["Books"],
                          "Evidence": original["Evidence"], "RawMentions": original["RawSources"] + " -> " + original["RawTargets"]})
        for row in changed:
            key = (row["Source"], relation, row["Target"])
            merged = normalized.setdefault(key, {"weight": 0., "confidence": 0., "books": set(),
                                                 "evidence": set(), "raw": set(), "originals": [],
                                                 "raw_sources": set(), "raw_targets": set()})
            merged["weight"] += item["weight"]
            merged["confidence"] = max(merged["confidence"], item["confidence"])
            for field in ("books", "evidence", "raw", "raw_sources", "raw_targets"):
                merged[field].update(item[field])
            merged["originals"].append(original)
    write_csv(output / "normalization_baseline_edges.csv", baseline, list(baseline[0]) if baseline else [])
    inventory = entity_inventory(baseline, normalized, classify)
    review = [entry for entry in inventory if entry["Decision"] == "review"]
    for entry in audit + inventory:
        contexts, paths = [], []
        candidates = [entry["Entity"], *entry["RawMentions"].split("|"), *entry["Evidence"].split("|")]
        for book in entry["Books"].split("|"):
            document = corpus.get(book)
            if not document:
                continue
            paths.append(document["path"])
            for candidate in candidates:
                candidate = norm(candidate)
                index = document["text"].find(candidate) if len(candidate) > 3 else -1
                if index >= 0:
                    contexts.append(f"{book}: " + document["text"][max(0, index - 120):index + len(candidate) + 120])
                    break
        entry["CorpusFiles"] = "|".join(paths)
        entry["SourceContext"] = "|".join(contexts)
        entry["SourceCheck"] = "literal mention/evidence found; review relation" if contexts else "needs source review"
    fields = ["Entity", "CanonicalEntities", "Action", "Books", "Evidence", "RawMentions", "CorpusFiles", "SourceContext", "SourceCheck"]
    write_csv(output / "entity_normalization_audit.csv", audit, fields)
    inventory_fields = list(inventory[0]) if inventory else []
    write_csv(output / "entity_inventory.csv", inventory, inventory_fields)
    write_csv(output / "entity_normalization_review.csv", review, inventory_fields)
    counts = {action: sum(entry["Decision"] == action for entry in inventory) for action in ("merge", "split", "keep", "review", "no_alias_candidate")}
    report = ["# Exhaustive entity audit", "",
              f"Every one of the {len({node for row in baseline for node in (row['Source'], row['Target'])})} pre-stage entity labels "
              f"and all {len({node for key in normalized for node in (key[0], key[2])})} emitted node labels are listed in `entity_inventory.csv`.", "",
              f"Inventory decisions (including labels no longer emitted): {counts}.", "",
              "`node_inventory_before_full_audit.csv` preserves the 1,429-node graph inspected after the missed grain aliases were reported. "
              "`entity_normalization_rules.csv` is the reviewed rule table: aliases, canonical types, explicit distinctions and unresolved referents. "
              "`entity_normalization_review.csv` contains all flagged entities across all five types, with candidate labels and available source contexts.", "",
              "Grain, grains, food grain, food grains, foodgrain and foodgrains share the grain node. Named cereal types remain distinct. "
              "Counts and young-animal modifiers qualify original mentions rather than creating commodity classes. "
              "Clear spelling, typography, named-place and named-person aliases are consolidated. "
              "Reviewed type corrections distinguish sites and activities from commodities, and people from places.", "",
              "User-requested salt groups: Tibetan salt includes rock salt and Himalayan salt; Indian salt includes refined salt. "
              "Generic salt remains separate. These analytical groupings preserve original labels and do not establish historical equivalence.", "",
              "Fuzzy similarity only proposes candidates. It never merges nodes. Generic titles, unqualified governments and unnamed "
              "lakes/rivers need source-specific identity resolution. Material, processing, origin and breed distinctions remain explicit unless a reviewed rule says otherwise. "
              "Legacy cleaning rules that may conflate people, places, activities or commodities are flagged in the inventory; recovering their original relations requires source review.", "",
              "The original assertion and its evidence remain attached after normalization. Counts are not commodity flow volumes. "
              "Source-context matches retrieve mentions; they do not establish that every extracted relation is entailed. "
              "The pre-normalization type reference prevents renamed output IDs from changing input pruning on the next rebuild. "
              "See `NORMALIZATION_SENSITIVITY.md` for topology and commodity-metric changes using fixed evidence acceptance.", ""]
    (output / "ENTITY_NORMALIZATION_AUDIT.md").write_text("\n".join(report), encoding="utf-8")
    return normalized


def self_check() -> None:
    for label, target in {
        "q e tibetans": "tibetans",
        "tibetan populations": "tibetans",
        "champas": "chang-pa",
        "thakali traders": "thakali traders and family",
        "thakali families": "thakali traders and family",
        "thakalis": "thakali traders and family",
        "thakali merchants": "thakali traders and family",
    }.items():
        for scenario in SCENARIOS:
            expected = label if scenario == "legacy" else target
            assert normalize_entity(label, scenario) == [expected], (label, scenario)
        assert CANONICAL_TYPES[target] == "GROUP", label
    assert normalize_entity("tibetan changpas") == ["tibetan changpas"]
    assert normalize_entity("tarali traders") == ["tarali traders"]
    assert normalize_entity("The Camels") == ["camels"]
    assert normalize_entity("camel") == ["camels"]
    assert normalize_entity("Sheep and Goats") == ["sheep", "goats"]
    assert normalize_entity("barley, wooden wares and other basic necessities") == ["barley", "wooden wares", "other basic necessities"]
    assert normalize_entity("the salt from this place") == ["salt"]
    for label in ("grain", "grains", "food grain", "food grains", "foodgrain", "foodgrains"):
        assert normalize_entity(label) == ["grain"], label
    for label, expected in {"the boat": "boat", "two sheep": "sheep", "nine camels": "camels",
                            "260 young goats": "goats", "a young yak": "yak", "tukche": "tukuche",
                            "himalayan hill states’ regional council": "himalayan hill states' regional council",
                            "m. petrovsky": "consul petrovsky", "maize": "corn"}.items():
        assert normalize_entity(label) == [expected], label
    for value in ("tibetan salt", "indian salt", "salt lakes", "salt mines", "wild camel", "yak butter", "sheep or goats"):
        assert normalize_entity(value) == [value], value
    assert normalize_entity("tibetan salt", "pooled_salt") == ["salt"]
    for label, target in {"tibetan salt": "tibetan salt", "rock salt": "tibetan salt",
                          "himalayan salt": "tibetan salt", "indian salt": "indian salt",
                          "refined salt": "indian salt"}.items():
        assert normalize_entity(label) == [target], label
        assert normalize_entity(label, "aliases") == [target], label
        assert normalize_entity(label, "legacy") == [label], label
        assert normalize_entity(label, "pooled_salt") == ["salt"], label
    assert normalize_entity("Rock Salt and Wool") == ["tibetan salt", "wool"]
    assert normalize_rows([{"Source": "rock salt", "Target": "himalayan salt"}]) == []
    for scenario in SCENARIOS:
        for value in ("the camels", "sheep and goats", "salt from the lake", "tibetan salt"):
            parts = normalize_entity(value, scenario)
            assert parts == list(dict.fromkeys(p for part in parts for p in normalize_entity(part, scenario)))
    rows = [{"Source": "camels", "Target": "the camels", "Weight": "2"}]
    assert not normalize_rows(rows)
    assert len(normalize_rows(rows, "legacy")) == 1
    for label in DECISIONS:
        parts = normalize_entity(label)
        assert parts == list(dict.fromkeys(p for part in parts for p in normalize_entity(part))), label
    source = [{"Source": "foodgrains", "Target": "grain", "SourceType": "COMMODITY", "TargetType": "COMMODITY"}]
    assert normalize_rows(source, "legacy") == source and normalize_rows(source) == []
    assert normalize_rows([{"Source": "trail1", "Target": "tukche"}])[0]["SourceType"] == "PERSON"


if __name__ == "__main__":
    self_check()
    print("normalization self-check passed")
