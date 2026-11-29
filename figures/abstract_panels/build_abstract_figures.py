"""Add abstract figures without rewriting the corpus or existing figures."""
from pathlib import Path
import csv
import hashlib
import math
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
from analyze_salt import graph_from, read_csv

OUT = Path(__file__).resolve().parent
DATA = ROOT / "pipeline" / "outputs"
COLORS = {"PERSON": "#4c72b0", "GROUP": "#8172b2", "LOCATION": "#55a868",
          "COMMODITY": "#c44e52", "CONCEPT": "#937860"}
MARKERS = {"PERSON": "o", "GROUP": "s", "LOCATION": "D", "COMMODITY": "^", "CONCEPT": "h"}
GOLD = "#e5aa20"
INK = "#26343f"


def save(fig, name):
    for suffix in ("png", "svg", "pdf"):
        fig.savefig(OUT / f"{name}.{suffix}", dpi=300, facecolor="white")
    plt.close(fig)


def salt_panel(ax, graph, subgraph):
    neighbours = sorted(set(subgraph) - {"salt"}, key=lambda n: (graph.nodes[n]["type"], n))
    positions = {"salt": np.array([0., 0.])}
    for i, node in enumerate(neighbours):
        angle = 2 * math.pi * (i + .35) / len(neighbours)
        positions[node] = np.array([math.cos(angle), math.sin(angle)])
    incident = [edge for edge in subgraph.edges if "salt" in edge]
    between = [edge for edge in subgraph.edges if "salt" not in edge]
    nx.draw_networkx_edges(subgraph, positions, edgelist=incident, ax=ax,
                           edge_color="#cbd1d5", width=.85, alpha=.8)
    nx.draw_networkx_edges(subgraph, positions, edgelist=between, ax=ax,
                           edge_color="#315f78", width=1.2, alpha=.75,
                           style="dashed")
    for kind, color in COLORS.items():
        nodes = [n for n in neighbours if graph.nodes[n]["type"] == kind]
        nx.draw_networkx_nodes(subgraph, positions, nodelist=nodes, ax=ax,
                               node_color=color, node_shape=MARKERS[kind],
                               node_size=70, edgecolors="white", linewidths=.6)
    nx.draw_networkx_nodes(subgraph, positions, nodelist=["salt"], ax=ax,
                           node_color=GOLD, node_size=540, edgecolors=INK, linewidths=1.3)
    ax.text(0, -.13, "SALT", ha="center", va="top", fontsize=11, weight="bold",
            color=INK, bbox=dict(facecolor="white", edgecolor="none", pad=1))
    for side in (-1, 1):
        nodes = sorted([n for n in neighbours if positions[n][0] * side > 0],
                       key=lambda n: positions[n][1])
        for node, y in zip(nodes, np.linspace(-1.22, 1.22, len(nodes))):
            x = side * 1.12
            label = textwrap.fill(node, width=24, break_long_words=False)
            ax.annotate(label, positions[node], xytext=(x, y),
                        ha="left" if side == 1 else "right", va="center",
                        fontsize=8.5, color=INK, linespacing=1.05,
                        arrowprops=dict(arrowstyle="-", color="#adb7bf", lw=.5,
                                        shrinkA=3, shrinkB=6))
    ax.set(xlim=(-2.2, 2.2), ylim=(-1.4, 1.4), aspect="equal")
    ax.axis("off")
    ax.set_title("A   Salt and its immediate neighbours", loc="left", fontsize=14,
                 weight="bold", color=INK, pad=22)
    ax.text(0, 1.02, f"{len(subgraph)} nodes · {subgraph.number_of_edges()} links · all neighbour-to-neighbour links retained",
            transform=ax.transAxes, fontsize=9, color="#586570")


def legend(fig, y=.105):
    handles = [Line2D([], [], marker="o", color="none", markerfacecolor=GOLD,
                      markeredgecolor=INK, markersize=8, label="Salt (focus)")]
    handles += [Line2D([], [], marker=MARKERS[k], color="none", markerfacecolor=c,
                       markeredgecolor="white", markersize=8, label=k.title())
                for k, c in COLORS.items()]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, y), ncol=6,
               frameon=False, fontsize=9, handletextpad=.4, columnspacing=1.4)


def removal_panel(ax, comparisons, baseline, title="B   Fragmentation after\n     commodity removal"):
    values = [int(row["components"]) - baseline for row in comparisons]
    names = [row["removed"].capitalize() for row in comparisons]
    ax.barh(names, values, height=.56,
            color=[GOLD if name == "Salt" else "#657f91" for name in names])
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) + 3)
    ax.set_xticks(range(0, max(values) + 1, 4))
    ax.set_xlabel("Increase in connected components", fontsize=10, labelpad=10)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#e7eaed", linewidth=.7)
    ax.tick_params(axis="both", labelsize=10, length=0, pad=7)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for i, value in enumerate(values):
        ax.text(value + .35, i, f"+{value}" if value else "0", va="center",
                fontsize=11, weight="bold", color=INK)
    ax.set_title(title, loc="left", fontsize=13, weight="bold", color=INK, pad=35)
    ax.text(0, 1.045, f"Validated graph · baseline: {baseline} components",
            transform=ax.transAxes, fontsize=9, color="#586570")


def overview_positions(graph):
    components = sorted(nx.connected_components(graph), key=lambda c: (-len(c), min(c)))
    positions = {}
    for i, nodes in enumerate(components):
        component = graph.subgraph(sorted(nodes))
        pos = nx.spring_layout(component, seed=27, iterations=150, weight="weight")
        if i == 0:
            centre, scale = np.array([.36, .5]), np.array([.34, .46])
        else:
            col, row = (i - 1) % 10, (i - 1) // 10
            centre = np.array([.745 + col * .026, .95 - row * .066])
            scale = np.array([.009, .022])
        for node, xy in pos.items():
            positions[node] = centre + xy * scale
    assert set(positions) == set(graph)
    return positions


def overview_panel(ax, graph, subgraph, positions, compact=False):
    nx.draw_networkx_edges(graph, positions, ax=ax, edge_color="#cad0d6",
                           alpha=.65, width=.25 if compact else .45)
    nx.draw_networkx_nodes(graph, positions, ax=ax, node_size=2 if compact else 7,
                           node_color="#bcc5cd", linewidths=0)
    nx.draw_networkx_edges(subgraph, positions, ax=ax, edge_color=GOLD,
                           alpha=.85, width=.65 if compact else 1.1)
    nx.draw_networkx_nodes(graph, positions, nodelist=sorted(set(subgraph) - {"salt"}),
                           ax=ax, node_size=8 if compact else 23,
                           node_color="#315f78", linewidths=0)
    nx.draw_networkx_nodes(graph, positions, nodelist=["salt"], ax=ax,
                           node_size=45 if compact else 160, node_color=GOLD,
                           edgecolors=INK, linewidths=.6)
    x, y = positions["salt"]
    ax.annotate("salt", (x, y), xytext=(12, 14), textcoords="offset points",
                fontsize=8 if compact else 11, weight="bold", color=INK,
                arrowprops=dict(arrowstyle="-", color=INK, lw=.6),
                bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.axvline(.713, ymin=.02, ymax=.98, color="#e1e5e8", lw=.6)
    ax.set(xlim=(-.015, 1.01), ylim=(-.025, 1.045))
    ax.axis("off")
    ax.set_title("Whole-network context" if compact else "Validated network · salt in context",
                 loc="left", fontsize=10 if compact else 16, weight="bold", color=INK,
                 pad=12 if compact else 35)
    ax.text(.35, -.015, "Largest component", ha="center", fontsize=7 if compact else 10, color="#586570")
    ax.text(.865, -.015, "Other components", ha="center", fontsize=7 if compact else 10, color="#586570")


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none",
                         "pdf.fonttype": 42, "text.color": INK, "axes.labelcolor": INK})
    inputs = [DATA / "edge_validation.csv", DATA / "salt_analysis/salt_commodity_removal_comparison.csv"]
    hashes = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
    rows = read_csv(inputs[0])
    graph = graph_from(rows, {"Validated"})
    baseline = nx.number_connected_components(graph)
    selected = {"salt", *graph.neighbors("salt")}
    subgraph = graph.subgraph(selected).copy()
    comparisons = [r for r in read_csv(inputs[1]) if r["view"] == "validated" and r["present"] == "True"]
    comparisons.sort(key=lambda r: (-(int(r["components"]) - baseline), r["removed"]))
    neighbour_count = graph.degree("salt")
    assert len(subgraph) == neighbour_count + 1
    for row in comparisons:
        remaining = graph.copy()
        remaining.remove_node(row["removed"])
        assert nx.number_connected_components(remaining) == int(row["components"]), row
    positions = overview_positions(graph)

    fig = plt.figure(figsize=(17, 11))
    salt_panel(fig.add_axes([.025, .19, .63, .69]), graph, subgraph)
    removal_panel(fig.add_axes([.74, .52, .225, .32]), comparisons, baseline)
    overview_panel(fig.add_axes([.71, .19, .27, .23]), graph, subgraph, positions, compact=True)
    legend(fig, y=.105)
    fig.text(.05, .075, f"A: induced subgraph of salt + all {neighbour_count} immediate neighbours; dashed lines connect neighbours.", fontsize=9)
    fig.text(.05, .052, "B: independent removal of one commodity at a time. Inset: all validated nodes and links; blue = salt's neighbours.", fontsize=9)
    fig.text(.05, .029, "Source-derived, undirected relation graph with audited entity normalization; layout is non-geographical.", fontsize=9, color="#586570")
    save(fig, "salt_abstract_composite")

    fig = plt.figure(figsize=(12, 10))
    salt_panel(fig.add_axes([.025, .19, .95, .68]), graph, subgraph)
    legend(fig, y=.08)
    fig.text(.055, .055, f"Selection: salt and all {neighbour_count} immediate neighbours; all {subgraph.number_of_edges()} links among selected nodes retained.", fontsize=9)
    fig.text(.055, .032, "Dashed lines: neighbour-to-neighbour links. Audited entity normalization; layout is non-geographical.", fontsize=9)
    save(fig, "salt_neighbourhood")

    fig, ax = plt.subplots(figsize=(8, 5.5))
    fig.subplots_adjust(left=.16, right=.9, top=.76, bottom=.2)
    removal_panel(ax, comparisons, baseline, "Commodity removal and network fragmentation")
    fig.text(.16, .045, "Each node is removed independently; the Tibetan and Indian salt groups remain separate.", fontsize=9, color="#586570")
    save(fig, "commodity_removal")

    fig, ax = plt.subplots(figsize=(12, 9))
    fig.subplots_adjust(left=.025, right=.98, top=.89, bottom=.18)
    overview_panel(ax, graph, subgraph, positions)
    fig.text(.04, .915, f"{len(graph):,} nodes · {graph.number_of_edges():,} undirected links · {baseline} components", fontsize=11)
    fig.legend(handles=[Patch(color=GOLD, label="Salt / neighbourhood links"),
                        Patch(color="#315f78", label=f"Salt's {neighbour_count} neighbours"),
                        Patch(color="#bcc5cd", label="Other nodes and links")],
               loc="lower center", bbox_to_anchor=(.5, .08), ncol=3, frameon=False)
    fig.text(.04, .055, "All components retained. Each component is laid out separately and packed for display; spacing is not a measured distance.", fontsize=9)
    fig.text(.04, .03, "Links represent source-derived relations, not mapped trade routes. Node positions are non-geographical.", fontsize=9, color="#586570")
    save(fig, "whole_network_overview")

    selected_rows = [r for r in rows if r["ValidationCategory"] == "Validated"
                     and r["Source"] in selected and r["Target"] in selected]
    with (OUT / "salt_neighbourhood_edges.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(selected_rows)
    with (OUT / "commodity_removal_plotted.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["commodity", "baseline_components", "components_after_removal", "increase"])
        for row in comparisons:
            writer.writerow([row["removed"], baseline, row["components"], int(row["components"]) - baseline])
    caption = (
        "Figure 1. Salt's connective position in the reconstructed Himalayan relation network. "
        f"(A) Node-induced subgraph containing salt and all {neighbour_count} immediate neighbours in the validated graph "
        f"({len(subgraph)} nodes, {subgraph.number_of_edges()} undirected links). All links among selected nodes are retained; dashed links connect "
        "neighbours to one another. Colour and shape indicate stored entity type; gold highlights salt. "
        "Labels use the pipeline's audited entity normalization. "
        "(B) Increase in connected components after independent removal of selected commodity nodes "
        f"from the full validated graph (baseline: {baseline} components). "
        + "; ".join(f"{r['removed']}: {int(r['components']) - baseline:+d}" for r in comparisons) + ". "
        f"The inset retains all {len(graph):,} nodes and {graph.number_of_edges():,} links, "
        "highlighting salt and its immediate neighbours. Components are laid out separately for display. "
        "The graph uses the existing analysis's undirected aggregation of source-derived relations. "
        "Salt denotes the generic salt node; the Tibetan and Indian salt groups remain separate. Pooled-salt results are reported in the normalization sensitivity analysis. "
        "Links do not necessarily represent physical trade routes, and positions are non-geographical. "
        "Node removal measures structural sensitivity of this reconstructed graph, not observed historical disruption.\n"
    )
    (OUT / "figure_caption.txt").write_text(caption)
    assert all(hashlib.sha256(p.read_bytes()).hexdigest() == hashes[p] for p in inputs)
    print(f"Checked {len(graph)} nodes, {graph.number_of_edges()} links, {baseline} components; all six removal results match.")
    print(f"Saved four figures in PNG / SVG / PDF, source rows, plotted values and caption to {OUT}")


if __name__ == "__main__":
    main()
