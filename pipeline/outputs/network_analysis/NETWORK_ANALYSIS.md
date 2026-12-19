# Network Analysis

This file contains general graph metrics only. Salt-specific analysis is generated separately by `pipeline/analyze_salt.py`.

## Graph Views
| view | nodes | edges | components | largest_component_nodes | density | average_degree | node_types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| validated | 1113 | 1201 | 115 | 846 | 0.001940765446941638 | 2.1581311769991016 | CONCEPT:463<br>LOCATION:260<br>GROUP:227<br>COMMODITY:119<br>PERSON:44 |
| validated_probable | 1251 | 1337 | 131 | 944 | 0.001709992006394884 | 2.137490007993605 | CONCEPT:497<br>LOCATION:302<br>GROUP:265<br>COMMODITY:138<br>PERSON:49 |
| validated_no_concept | 542 | 564 | 83 | 327 | 0.0038469146244142663 | 2.081180811808118 | LOCATION:213<br>GROUP:192<br>COMMODITY:98<br>PERSON:39 |
| validated_probable_no_concept | 627 | 646 | 93 | 397 | 0.0032917029722141543 | 2.0606060606060606 | LOCATION:249<br>GROUP:224<br>COMMODITY:112<br>PERSON:42 |
| validated_trade_only | 768 | 816 | 90 | 550 | 0.0027705345501955673 | 2.125 | CONCEPT:324<br>LOCATION:165<br>GROUP:156<br>COMMODITY:108<br>PERSON:15 |
| validated_probable_trade_only | 864 | 903 | 107 | 607 | 0.002422106347367066 | 2.0902777777777777 | CONCEPT:342<br>LOCATION:197<br>GROUP:181<br>COMMODITY:126<br>PERSON:18 |

## Louvain Community Stability
| view | metric | median | min | max |
| --- | --- | --- | --- | --- |
| validated | modularity | 0.7673951910666446 | 0.7626838998374715 | 0.7728284398914601 |
| validated | communities | 22.0 | 21.0 | 24.0 |
| validated_probable | modularity | 0.7806687303405575 | 0.7725075176233861 | 0.7827530238762668 |
| validated_probable | communities | 24.0 | 22.0 | 26.0 |
| validated_no_concept | modularity | 0.6742548750085376 | 0.6677395669694693 | 0.6756667918858001 |
| validated_no_concept | communities | 15.0 | 13.0 | 15.0 |
| validated_probable_no_concept | modularity | 0.7075078549073304 | 0.7025312973739547 | 0.708761736515233 |
| validated_probable_no_concept | communities | 16.0 | 14.0 | 17.0 |
| validated_trade_only | modularity | 0.7608199828014799 | 0.7556355864839865 | 0.7631834243843219 |
| validated_trade_only | communities | 16.0 | 15.0 | 17.0 |
| validated_probable_trade_only | modularity | 0.767013657221443 | 0.7636946664669598 | 0.7719529962827303 |
| validated_probable_trade_only | communities | 17.0 | 16.0 | 18.0 |

## Editable Notes

- Add interpretation here.
- Add figure/table decisions here.
- Add reviewer caveats here.
