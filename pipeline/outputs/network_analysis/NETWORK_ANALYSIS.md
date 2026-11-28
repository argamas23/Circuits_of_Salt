# Network Analysis

This file contains general graph metrics only. Salt-specific analysis is generated separately by `pipeline/analyze_salt.py`.

## Graph Views
| view | nodes | edges | components | largest_component_nodes | density | average_degree | node_types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| validated | 1119 | 1208 | 115 | 852 | 0.0019311901598827218 | 2.1590705987488827 | CONCEPT:471<br>LOCATION:260<br>GROUP:227<br>COMMODITY:120<br>PERSON:41 |
| validated_probable | 1258 | 1345 | 131 | 951 | 0.0017011255253568886 | 2.138314785373609 | CONCEPT:505<br>LOCATION:302<br>GROUP:268<br>COMMODITY:138<br>PERSON:45 |
| validated_no_concept | 532 | 545 | 82 | 319 | 0.003858516347365589 | 2.0488721804511276 | LOCATION:208<br>GROUP:189<br>COMMODITY:100<br>PERSON:35 |
| validated_probable_no_concept | 617 | 628 | 92 | 389 | 0.0033046370161443094 | 2.0356564019448946 | LOCATION:243<br>GROUP:223<br>COMMODITY:113<br>PERSON:38 |
| validated_trade_only | 773 | 822 | 90 | 555 | 0.002754894797873838 | 2.1267787839586028 | CONCEPT:330<br>LOCATION:164<br>GROUP:156<br>COMMODITY:109<br>PERSON:14 |
| validated_probable_trade_only | 870 | 910 | 107 | 613 | 0.0024073118791582346 | 2.0919540229885056 | CONCEPT:348<br>LOCATION:196<br>GROUP:183<br>COMMODITY:126<br>PERSON:17 |

## Louvain Community Stability
| view | metric | median | min | max |
| --- | --- | --- | --- | --- |
| validated | modularity | 0.7757330781660792 | 0.7692233424877712 | 0.7777093735659546 |
| validated | communities | 22.0 | 20.0 | 24.0 |
| validated_probable | modularity | 0.7855158426180496 | 0.782394049747404 | 0.7874334695939297 |
| validated_probable | communities | 24.0 | 22.0 | 27.0 |
| validated_no_concept | modularity | 0.6960342869952097 | 0.6861078217816957 | 0.6984830100044345 |
| validated_no_concept | communities | 15.0 | 13.0 | 15.0 |
| validated_probable_no_concept | modularity | 0.7255578599225778 | 0.720890662530195 | 0.7268937853840871 |
| validated_probable_no_concept | communities | 16.0 | 12.0 | 17.0 |
| validated_trade_only | modularity | 0.7658878555324315 | 0.7601447782980691 | 0.7669492137819401 |
| validated_trade_only | communities | 16.0 | 16.0 | 18.0 |
| validated_probable_trade_only | modularity | 0.77230550903295 | 0.7663634754428725 | 0.7765228021283903 |
| validated_probable_trade_only | communities | 18.0 | 17.0 | 20.0 |

## Editable Notes

- Add interpretation here.
- Add figure/table decisions here.
- Add reviewer caveats here.
