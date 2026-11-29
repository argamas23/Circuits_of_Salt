"""Extend the commodity comparison; keep existing figures and graph data intact."""
import csv
import hashlib

from build_abstract_figures import DATA, OUT, INK, graph_from, read_csv, removal_panel, save
import matplotlib.pyplot as plt
import networkx as nx


def main():
    source = DATA / "edge_validation.csv"
    original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    graph = graph_from(read_csv(source), {"Validated"})
    baseline = nx.number_connected_components(graph)
    rows = []
    for node, data in graph.nodes(data=True):
        if data.get("type") != "COMMODITY":
            continue
        remaining = graph.copy()
        remaining.remove_node(node)
        components = nx.number_connected_components(remaining)
        rows.append({"removed": node, "degree": graph.degree(node),
                     "baseline_components": baseline, "components": components,
                     "increase": components - baseline,
                     "plotted": (graph.degree(node) >= 4 and node not in {"tibetan salt", "indian salt"})
                                or node in {"rice", "blankets"}})
    rows.sort(key=lambda row: (-row["increase"], -row["degree"], row["removed"]))
    plotted = [row for row in rows if row["plotted"]]
    assert {"rice", "blankets"} <= {row["removed"] for row in plotted}
    assert not {"tibetan salt", "indian salt"} & {row["removed"] for row in plotted}
    by_node = {row["removed"]: row for row in rows}
    replacement_degrees = f"rice (degree {by_node['rice']['degree']}) and blankets (degree {by_node['blankets']['degree']})"
    for original in read_csv(DATA / "salt_analysis/salt_commodity_removal_comparison.csv"):
        if original["view"] == "validated" and original["present"] == "True":
            assert by_node[original["removed"]]["components"] == int(original["components"])
    # On a simple undirected graph, removing v changes components by c(C-v) - 1.
    for row in rows:
        component = graph.subgraph(nx.node_connected_component(graph, row["removed"])).copy()
        component.remove_node(row["removed"])
        assert row["increase"] == nx.number_connected_components(component) - 1
    assert {"salt", "grain", "tea", "barley", "pashm", "wool"} <= {r["removed"] for r in plotted}

    plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none",
                         "pdf.fonttype": 42, "text.color": INK, "axes.labelcolor": INK})
    fig, ax = plt.subplots(figsize=(10, 11))
    fig.subplots_adjust(left=.24, right=.92, top=.83, bottom=.15)
    removal_panel(ax, plotted, baseline, "Commodity removal and network fragmentation")
    ax.set_title("Commodity removal and network fragmentation", loc="left",
                 fontsize=15, weight="bold", color=INK, pad=64)
    ax.text(0, 1.085, f"{len(plotted)} selected nodes; {replacement_degrees} included",
            transform=ax.transAxes, fontsize=10, color="#586570")
    fig.text(.24, .068, "Selection uses degree before removal, not the fragmentation result.", fontsize=9)
    fig.text(.24, .046, "Independent removal after audited normalization; the Tibetan and Indian salt groups remain separate.",
             fontsize=8.5, color="#586570")
    save(fig, "commodity_removal_extended")
    with (OUT / "commodity_removal_all_nodes.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    caption = (
        f"Expanded commodity-node removal comparison. The {len(plotted)} plotted commodity nodes "
        "are selected at degree four or above in the validated, undirected graph, with "
        f"{replacement_degrees} explicitly included to replace Tibetan salt and Indian salt in the display. "
        "The omitted salt nodes remain in the graph and the complete results CSV. "
        "Selection uses degree in the original graph, independently of the removal result. "
        f"Bars show the change from {baseline} connected components after independently removing "
        "each node and its incident links. Rows are ordered by component increase, then by degree "
        f"and label. Salt yields a change of {by_node['salt']['increase']:+d} ({baseline} to {by_node['salt']['components']} components). Results for all {len(rows)} "
        "commodity-labelled nodes are provided in commodity_removal_all_nodes.csv. Labels use "
        "audited alias consolidation and explicit commodity-list splitting. The Tibetan and Indian salt groups remain separate. "
        "This measures fragmentation of the reconstructed relation graph, not observed "
        "historical disruption or relative trade volume.\n"
    )
    (OUT / "commodity_removal_extended_caption.txt").write_text(caption)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash
    print(f"Checked all {len(rows)} commodity removals; plotted {len(plotted)} nodes; original six results match.")
    print(f"New PNG, PDF, SVG, caption and complete CSV saved in {OUT}")


if __name__ == "__main__":
    main()
