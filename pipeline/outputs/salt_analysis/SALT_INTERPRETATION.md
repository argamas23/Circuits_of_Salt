# Salt Interpretation

This file interprets only salt-specific metrics and evidence.

## Main Claim

Salt is the most structurally central commodity in the validated graph, but the claim should remain commodity-specific rather than network-total.

## Centrality

In the validated graph, salt has degree 45, strength 53.0, betweenness 0.1867938297237308, and PageRank 0.013819695949356468.

In stricter views it remains central: no-CONCEPT degree 34 with betweenness 0.31261130519617997; trade-only degree 36 with betweenness 0.30093208590553294.

## Removal And Null Model

Removing salt leaves the validated graph's largest component with 821 nodes and causes global efficiency loss 0.010781055706417783.

The commodity-label null gives p_ge_salt 0.009900990099009901 for degree and 0.009900990099009901 for removal impact.

Interpretation: salt is unusual among commodity labels, not necessarily stronger than all places or institutions.

## All-Node Baseline

The strongest degree/strength-matched all-node comparison is sherpas (GROUP), with removal efficiency loss 0.010484199348681653.

## Community And Brokerage

Salt's validated Louvain community has median size 74.0, with participation 0.5876543209876544.

The most common shortest-path class through salt is CONCEPT--GROUP, with 18167 pair paths.

Interpretation: salt works best as a brokerage claim: it connects commodity, place, and actor relations inside the extracted graph.

## Evidence Audit

The validated graph has 50 salt edges; 21 are flagged for manual review because of generic entities, missing evidence, or zero confidence.

Interpretation: review the flagged rows before using edge-level examples in prose.

## Source Robustness

Salt remains present after dropping the largest sources. The largest listed betweenness reduction occurs when dropping TransHimalayan_Traders_Fisher, where salt betweenness is 0.18289849414864376.

## Defensible Wording

> Salt is the most structurally central commodity in the validated Himalayan trade knowledge graph, combining high commodity degree, high brokerage, and unusually large removal impact across robustness views.

Avoid: salt is the single backbone of the entire Himalayan economy.

## Editable Notes

<!-- EDITABLE_NOTES_START -->
- Add historical interpretation notes here.
- Add caveats from new sources here.
- Add paper wording decisions here.
<!-- EDITABLE_NOTES_END -->
