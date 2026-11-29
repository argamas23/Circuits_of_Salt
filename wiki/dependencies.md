# Dependencies, integrations and API boundaries

Last verified: 2026-11-29. Status: imports, configuration and call sites inspected;
installed versions, services and live endpoints not tested.

Use [README Requirements](../README.md#requirements) for existing installation
instructions. No lockfile, requirements file or Python package manifest was
found; version compatibility is unverified. This wiki adds no runtime dependencies.

## Python and platform dependencies

| Dependency | Observed use / source |
| --- | --- |
| Python | README specifies 3.10+; source uses modern union annotations. Scripts run directly rather than as an installed package. |
| PyMuPDF (`fitz`) | PDF extraction, page candidates and corpus PDF counts in [extract_text](../pipeline/extract_text.py), [verify_citations](../pipeline/verify_citations.py), [audit_corpus](../pipeline/audit_corpus.py). |
| `textrazor` | Entity/topic SDK in [extract_entities](../pipeline/extract_entities.py). |
| `ollama` | Chat SDK in [extract_relations](../pipeline/extract_relations.py); model constant `llama3`. |
| `networkx` | Graph projection, metrics, PageRank, Louvain and figure layouts in [analyze_salt](../pipeline/analyze_salt.py), [analyze_network](../pipeline/analyze_network.py), sensitivity and abstract figure modules. |
| `matplotlib`, `numpy` | Plotting/positions in [abstract figures](../figures/abstract_panels/build_abstract_figures.py); Matplotlib also builds the geography map. |
| Pillow (`PIL`) | Raster overlays/fonts in [add_figure_legends](../figures/paper_pngs/add_figure_legends.py). |
| Standard library | CLI, subprocess orchestration, CSV/JSON, regex, path handling, concurrency, Unicode, fuzzy candidate search and hashing. |
| Documented but not directly imported | README lists `spacy`, `pandas`, `tqdm` and `en_core_web_sm`; no direct imports/model loads in the inspected current first-party Python. They may be legacy requirements; do not remove them without separate compatibility review. |

NetworkX PageRank can depend on additional numerical packages in its installed
version; transitive requirements were not resolved here. Source imports alone
do not establish a complete environment specification.

| System/asset | Use |
| --- | --- |
| `make`, shell | [Makefile](../Makefile) wrappers; not required when invoking scripts directly. |
| `python3` | Hardcoded extraction child commands in [pipeline.py](../pipeline/pipeline.py); `PYTHON` override does not propagate to every child. |
| Ollama service and downloaded `llama3` | Required for relation extraction; setup remains in README. |
| Tesseract | Optional extraction fallback, found via `shutil.which`; called with `--psm 6`, 300-DPI page images. |
| Browser, bundled vis-network 9.1.2 / Cytoscape 3.30.4 | [pipeline/lib](../pipeline/lib/) assets and inline JS viewers; no npm build or CDN call required by the viewer scaffolds. Cytoscape also requires vis-network for initial layout. |
| DejaVu fonts | Absolute system font paths in the Pillow legend helper; figure portability depends on fonts. |
| Local GeoJSON | [country asset](../figures/maps/ne_110m_admin_0_countries.geojson), optional background for [map builder](../figures/maps/build_himalayan_salt_trade_map.py). Missing asset silently omits the background. |

## API endpoint inventory

There are **no project-owned HTTP endpoints** in the inspected sources. The
public interfaces are CLIs and files described in [workflows](workflows.md) and
[data models](data-models.md). No authentication service, HTTP route handlers or
API response schema is implemented here.

| External boundary | Request and result | Configuration / verification limit |
| --- | --- | --- |
| TextRazor SDK | `TextRazor(extractors=["entities", "topics"])`, `client.analyze(text)` returns SDK entities/topics; text chunks leave the process for this service. | `load_api_key("TextRazor")` first reads `TEXTRAZOR_API_KEY`, then a local ignored key file. Project does not specify an HTTP URL, route or SDK transport version. Never copy credential values into wiki. |
| Ollama SDK | `ollama.chat(model=MODEL_NAME, messages=[...])`; response read from `message.content`, parsed for triples. Prompts include source text and selected topics. | Repository specifies model `llama3`, not an explicit host/port or HTTP route. README intends local service use; actual transport destination is an environment/SDK property, unverified here. |
| Static browser | Reads embedded JSON and relative CSS/JS; Cytoscape exports a browser Blob/download. | No application fetch, database or server-side write path in the inspected viewer code. Hosting is optional; [.htaccess](../pipeline/.htaccess) only sets expiry behavior. |

No production OpenAI SDK call was found. An entry in a credential template does
not establish an active integration. See [health](documentation-health.md) for
existing TLS configuration and extraction failure-handling limits.

Related: [architecture](architecture.md), [modules](modules.md), [maintenance](maintenance.md).
