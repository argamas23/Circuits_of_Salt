# Exhaustive entity audit

Every one of the 1436 pre-stage entity labels and all 1367 emitted node labels are listed in `entity_inventory.csv`.

Inventory decisions (including labels no longer emitted): {'merge': 80, 'split': 18, 'keep': 61, 'review': 233, 'no_alias_candidate': 1073}.

`node_inventory_before_full_audit.csv` preserves the 1,429-node graph inspected after the missed grain aliases were reported. `entity_normalization_rules.csv` is the reviewed rule table: aliases, canonical types, explicit distinctions and unresolved referents. `entity_normalization_review.csv` contains all flagged entities across all five types, with candidate labels and available source contexts.

Grain, grains, food grain, food grains, foodgrain and foodgrains share the grain node. Named cereal types remain distinct. Counts and young-animal modifiers qualify original mentions rather than creating commodity classes. Clear spelling, typography, named-place and named-person aliases are consolidated. Reviewed type corrections distinguish sites and activities from commodities, and people from places.

User-requested salt groups: Tibetan salt includes rock salt and Himalayan salt; Indian salt includes refined salt. Generic salt remains separate. These analytical groupings preserve original labels and do not establish historical equivalence.

Fuzzy similarity only proposes candidates. It never merges nodes. Generic titles, unqualified governments and unnamed lakes/rivers need source-specific identity resolution. Material, processing, origin and breed distinctions remain explicit unless a reviewed rule says otherwise. Legacy cleaning rules that may conflate people, places, activities or commodities are flagged in the inventory; recovering their original relations requires source review.

The original assertion and its evidence remain attached after normalization. Counts are not commodity flow volumes. Source-context matches retrieve mentions; they do not establish that every extracted relation is entailed. The pre-normalization type reference prevents renamed output IDs from changing input pruning on the next rebuild. See `NORMALIZATION_SENSITIVITY.md` for topology and commodity-metric changes using fixed evidence acceptance.
