# Network Analysis

This file contains general graph metrics only. Salt-specific analysis is generated separately by `pipeline/analyze_salt.py`.

## Graph Views
| view | nodes | edges | components | largest_component_nodes | density | average_degree | node_types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| validated | 1117 | 1206 | 115 | 850 | 0.0019349062870014728 | 2.1593554162936437 | CONCEPT:471<br>LOCATION:260<br>GROUP:227<br>COMMODITY:118<br>PERSON:41 |
| validated_probable | 1256 | 1343 | 131 | 949 | 0.0017040119775674372 | 2.138535031847134 | CONCEPT:505<br>LOCATION:302<br>GROUP:268<br>COMMODITY:136<br>PERSON:45 |
| validated_no_concept | 530 | 543 | 82 | 317 | 0.0038734529371901418 | 2.049056603773585 | LOCATION:208<br>GROUP:189<br>COMMODITY:98<br>PERSON:35 |
| validated_probable_no_concept | 615 | 626 | 92 | 387 | 0.0033155901591589206 | 2.035772357723577 | LOCATION:243<br>GROUP:223<br>COMMODITY:111<br>PERSON:38 |
| validated_trade_only | 771 | 820 | 90 | 553 | 0.002762477470648677 | 2.127107652399481 | CONCEPT:330<br>LOCATION:164<br>GROUP:156<br>COMMODITY:107<br>PERSON:14 |
| validated_probable_trade_only | 868 | 908 | 107 | 611 | 0.0024131094563062416 | 2.0921658986175116 | CONCEPT:348<br>LOCATION:196<br>GROUP:183<br>COMMODITY:124<br>PERSON:17 |

## Louvain Community Stability
| view | metric | median | min | max |
| --- | --- | --- | --- | --- |
| validated | modularity | 0.7752663660008396 | 0.7691142866300645 | 0.777084745391706 |
| validated | communities | 22.0 | 21.0 | 23.0 |
| validated_probable | modularity | 0.7836882796870002 | 0.7811828325751073 | 0.7856068682007256 |
| validated_probable | communities | 24.0 | 24.0 | 26.0 |
| validated_no_concept | modularity | 0.6949707371509046 | 0.6873114726936927 | 0.6981467674419738 |
| validated_no_concept | communities | 14.0 | 12.0 | 14.0 |
| validated_probable_no_concept | modularity | 0.7253904421537442 | 0.7147542887990679 | 0.7265999501163383 |
| validated_probable_no_concept | communities | 15.0 | 14.0 | 16.0 |
| validated_trade_only | modularity | 0.7648987599722511 | 0.759157489305122 | 0.7662536853971558 |
| validated_trade_only | communities | 15.0 | 15.0 | 17.0 |
| validated_probable_trade_only | modularity | 0.7700289272265416 | 0.7681812611484048 | 0.7745143872102928 |
| validated_probable_trade_only | communities | 17.0 | 16.0 | 18.0 |

## Editable Notes

- Add interpretation here.
- Add figure/table decisions here.
- Add reviewer caveats here.
