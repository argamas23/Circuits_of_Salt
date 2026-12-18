# Network Analysis

This file contains general graph metrics only. Salt-specific analysis is generated separately by `pipeline/analyze_salt.py`.

## Graph Views
| view | nodes | edges | components | largest_component_nodes | density | average_degree | node_types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| validated | 1113 | 1201 | 115 | 846 | 0.001940765446941638 | 2.1581311769991016 | CONCEPT:466<br>LOCATION:260<br>GROUP:226<br>COMMODITY:118<br>PERSON:43 |
| validated_probable | 1251 | 1337 | 131 | 944 | 0.001709992006394884 | 2.137490007993605 | CONCEPT:500<br>LOCATION:302<br>GROUP:266<br>COMMODITY:136<br>PERSON:47 |
| validated_no_concept | 539 | 563 | 82 | 326 | 0.00388299963446007 | 2.089053803339518 | LOCATION:213<br>GROUP:191<br>COMMODITY:98<br>PERSON:37 |
| validated_probable_no_concept | 624 | 646 | 92 | 396 | 0.003323455570646582 | 2.0705128205128207 | LOCATION:249<br>GROUP:224<br>COMMODITY:111<br>PERSON:40 |
| validated_trade_only | 768 | 816 | 90 | 550 | 0.0027705345501955673 | 2.125 | CONCEPT:326<br>LOCATION:165<br>GROUP:156<br>COMMODITY:107<br>PERSON:14 |
| validated_probable_trade_only | 864 | 903 | 107 | 607 | 0.002422106347367066 | 2.0902777777777777 | CONCEPT:344<br>LOCATION:197<br>GROUP:182<br>COMMODITY:124<br>PERSON:17 |

## Louvain Community Stability
| view | metric | median | min | max |
| --- | --- | --- | --- | --- |
| validated | modularity | 0.7673951910666446 | 0.7626838998374715 | 0.7728284398914601 |
| validated | communities | 22.0 | 21.0 | 24.0 |
| validated_probable | modularity | 0.7806687303405575 | 0.7725075176233861 | 0.7827530238762668 |
| validated_probable | communities | 24.0 | 22.0 | 26.0 |
| validated_no_concept | modularity | 0.6723061522436993 | 0.6651953418482345 | 0.6744523085854791 |
| validated_no_concept | communities | 14.5 | 13.0 | 15.0 |
| validated_probable_no_concept | modularity | 0.7042981277925495 | 0.6964919333960753 | 0.705487483591154 |
| validated_probable_no_concept | communities | 16.0 | 14.0 | 17.0 |
| validated_trade_only | modularity | 0.7608199828014799 | 0.7556355864839865 | 0.7631834243843219 |
| validated_trade_only | communities | 16.0 | 15.0 | 17.0 |
| validated_probable_trade_only | modularity | 0.767013657221443 | 0.7636946664669598 | 0.7719529962827303 |
| validated_probable_trade_only | communities | 17.0 | 16.0 | 18.0 |

## Editable Notes

- Add interpretation here.
- Add figure/table decisions here.
- Add reviewer caveats here.
