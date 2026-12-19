// Run with: node pipeline/tests/cytoscape_presentation.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const cytoscape = require('../lib/cytoscape-3.30.4/cytoscape.min.js');

for (const file of ['network_cytoscape.html', 'outputs/network_cytoscape.html']) {
  const html = fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
  const cy = cytoscape({ headless: true, styleEnabled: true,
    style: [{ selector: 'node', style: { width: 'data(size)', height: 'data(size)', 'font-size': 13 } }],
    elements: [
      { data: { id: 'salt', size: 20, degree: 40 } },
      { data: { id: 'neighbour', size: 12, degree: 1 } },
      { data: { id: 'other', size: 10, degree: 1 } },
      { data: { id: 'link', source: 'salt', target: 'neighbour' } }
    ]
  });
  const buttons = new Map();
  const document = {
    getElementById(id) {
      if (!buttons.has(id)) buttons.set(id, { setAttribute(name, value) { this[name] = value; } });
      return buttons.get(id);
    }
  };
  const start = html.indexOf('    let presentationMode = null;');
  const end = html.indexOf('    function applyFilters(', start);
  assert(start >= 0 && end > start);
  const api = new Function('cy', 'document', 'buildPaperView', html.slice(start, end) + '\nreturn { showPresentation, updatePresentationScale, clearHighlight, findPresentationOffset };')(cy, document, () => ({ nodes: new Set(), edges: new Set() }));
  const occupied = [{ x1: -12, x2: 12, y1: -12, y2: 12 }];
  for (let i = 0; i < 48; i++) {
    const placed = api.findPresentationOffset({ x1: -45, x2: 45, y1: 0, y2: 22 }, occupied);
    assert(occupied.every(box => placed.box.x2 <= box.x1 - 4 || placed.box.x1 >= box.x2 + 4
      || placed.box.y2 <= box.y1 - 4 || placed.box.y1 >= box.y2 + 4));
    occupied.push(placed.box);
  }
  const original = JSON.stringify(cy.nodes().map(n => n.data()));
  const positions = JSON.stringify(cy.nodes().map(n => n.position()));
  for (const mode of ['salt', 'degree']) {
    api.showPresentation(mode);
    assert.equal(cy.nodes('.presentation-focus').length, 2);
    assert(cy.getElementById('other').hasClass('faded'));
    assert.notEqual(JSON.stringify(cy.nodes().map(n => n.position())), positions);
    assert.equal(parseFloat(cy.getElementById('neighbour').style('text-margin-x')), 0);
    for (const zoom of [0.12, 0.25, 0.5, 1]) {
      cy.zoom(zoom);
      api.updatePresentationScale();
      for (const node of cy.nodes('.presentation-focus')) {
        assert(parseFloat(node.style('font-size')) * zoom >= 13 - 1e-6);
        assert(parseFloat(node.style('width')) * zoom >= 14 - 1e-6);
      }
      assert(parseFloat(cy.getElementById('salt').style('width')) * zoom >= 22 - 1e-6);
      const a = cy.getElementById('salt').renderedBoundingBox();
      const b = cy.getElementById('neighbour').renderedBoundingBox();
      assert(a.x2 <= b.x1 - 4 || a.x1 >= b.x2 + 4 || a.y2 <= b.y1 - 4 || a.y1 >= b.y2 + 4);
      const placed = JSON.stringify(cy.nodes().map(n => n.position()));
      api.updatePresentationScale();
      assert.equal(JSON.stringify(cy.nodes().map(n => n.position())), placed, 'repeated sizing must not drift');
    }
    api.clearHighlight();
    assert.equal(cy.nodes('.presentation-focus, .faded').length, 0);
    assert.equal(parseFloat(cy.getElementById('salt').style('width')), 20);
    assert.equal(parseFloat(cy.getElementById('salt').style('font-size')), 13);
    assert.equal(JSON.stringify(cy.nodes().map(n => n.data())), original);
    assert.equal(JSON.stringify(cy.nodes().map(n => n.position())), positions);
    assert.equal(parseFloat(cy.getElementById('salt').style('text-margin-x')), 0);
  }
  assert(!html.includes('id="salt-neighbours-button"'));
  assert(!html.includes('Fig. 3 Salt layer'));
  assert(html.includes('value="SALT_COMMODITY">Fig. 3 Salt + neighbours'));
  const nodesData = JSON.parse(html.match(/id="graph-nodes-data"[^>]*>([\s\S]*?)<\/script>/)[1]);
  const edgesData = JSON.parse(html.match(/id="graph-edges-data"[^>]*>([\s\S]*?)<\/script>/)[1]);
  const correctedTypes = {
    "assistant commissioner of nyoma": "PERSON",
    "pastoral and forest products for goods required by the pastoralists and peasants": "COMMODITY",
    "tibetan government": "CONCEPT",
    "wool of the pastoralists": "COMMODITY",

    shamma: 'GROUP', 'korzok monastery': 'GROUP', 'thugje monastery': 'GROUP',
    azem: 'PERSON', 'suraj sen': 'PERSON', 'tsering samphel': 'PERSON'
  };
  for (const [id, type] of Object.entries(correctedTypes)) {
    const node = nodesData.find(node => node.id === id);
    assert(node, id + ' must not be pruned');
    assert.equal(node.type, type);
  }
  const monasteries = nodesData.filter(node => /\bmonaster(?:y|ies)\b/i.test(node.id));
  assert.equal(monasteries.length, 6);
  for (const node of monasteries) assert.equal(node.type, 'GROUP', node.id);
  const graph = cytoscape({ headless: true, elements: [
    ...nodesData.map(node => ({ data: { ...node, bg: node.color.background } })),
    ...edgesData.map(edge => ({ data: { ...edge, source: edge.from, target: edge.to, visibleLabel: edge.label } }))
  ] });
  const controls = new Map(Object.entries({
    'filter-type': { value: 'ALL' }, 'filter-relation': { value: 'ALL' },
    'filter-circuit': { value: 'ALL' }, 'filter-support': { value: 'ALL' },
    'paper-view': { value: 'ALL' }, 'search-node': { value: '' },
    'core-only': { checked: false }, 'large-components-only': { checked: false },
    'show-edge-labels': { checked: true }, 'degree-neighbours-button': { setAttribute() {} }
  }));
  const viewDocument = { getElementById(id) { assert(controls.has(id), id); return controls.get(id); } };
  const builder = html.slice(html.indexOf('    const fitPadding ='), html.indexOf('    function runLayout('));
  const viewCode = html.slice(start, html.indexOf('    function resetView()', start));
  const views = new Function('cy', 'document', 'edgesData', 'nodeById', 'circuitByNode', 'componentSizeByNode', 'updateCounts',
    builder + viewCode + '\nreturn { applyFilters, clearHighlight, buildPaperView };')(
      graph, viewDocument, edgesData, new Map(nodesData.map(node => [node.id, node])), new Map(), new Map(), () => {}
    );
  const beforeData = JSON.stringify(graph.elements().map(element => element.data()));
  const beforePositions = JSON.stringify(graph.nodes().map(node => node.position()));
  for (const view of ['SALT_COMMODITY', 'RUPSHU_TSO_KAR', 'GOVERNANCE']) {
    controls.get('paper-view').value = view;
    views.clearHighlight();
    views.applyFilters(true);
    assert.equal(graph.elements('.hidden').length, 0, 'theme keeps the full graph as context');
    if (view === 'SALT_COMMODITY') {
      // Freeze relation identities; generated edge IDs can change after a rebuild.
      const layerKeys = [
        ["amdowa tribes", "supplies", "salt"],
        ["azem", "extracts_from", "tso kar"],
        ["bhotias", "depends_on", "tibet"],
        ["bhotias", "supplies", "salt"],
        ["bhotias", "trades_with", "tibet"],
        ["bhotias", "trades_with", "tibetans"],
        ["bhotias", "transports_via", "salt"],
        ["bhotias of panchsati and barthapale", "transports_via", "salt"],
        ["chang-pa", "extracts_from", "salt"],
        ["chang-pa", "trades_with", "traders from northern british india"],
        ["chang-pa", "transports_via", "sheep"],
        ["chang-pa goats", "supplies", "pashm"],
        ["chinese government", "transports_via", "salt"],
        ["consumers", "trades_with", "salt"],
        ["dolpo", "depends_on", "salt"],
        ["farmers from lower ladakh (or sham)", "transports_via", "apricots"],
        ["farmers from lower ladakh (or sham)", "transports_via", "grain"],
        ["farmers from lower ladakh (or sham)", "transports_via", "salt"],
        ["farmers from lower ladakh (or sham)", "transports_via", "walnuts"],
        ["farmers from lower ladakh (or sham)", "transports_via", "white radish"],
        ["garhwal", "supplies", "salt"],
        ["goats", "transports_via", "saddle-bags"],
        ["himalayan farmers", "trades_with", "salt"],
        ["humlis", "trades_with", "salt"],
        ["jumla and botechaur", "trades_with", "salt"],
        ["korzok monastery", "supplies", "tsering samphel"],
        ["men", "extracts_from", "salt"],
        ["men", "extracts_from", "tso kar"],
        ["newars", "trades_with", "salt"],
        ["nomads", "trades_with", "salt"],
        ["nomads", "trades_with", "tso kar"],
        ["nomads of the lake area", "transports_via", "salt"],
        ["purangbas", "supplies", "salt"],
        ["rupshu", "extracts_from", "salt"],
        ["rupshu", "extracts_from", "tso kar"],
        ["rupshu", "supplies", "kharnak"],
        ["rupshu", "trades_with", "barley"],
        ["rupshu", "trades_with", "dozum fair"],
        ["rupshu", "trades_with", "rice"],
        ["rupshu", "trades_with", "spices"],
        ["rupshu", "trades_with", "sugar"],
        ["rupshu", "trades_with", "tea"],
        ["rupshu", "trades_with", "tibet"],
        ["rupshu nomads", "trades_with", "barley"],
        ["rupshu nomads", "trades_with", "other basic necessities"],
        ["rupshu nomads", "trades_with", "wooden wares"],
        ["salt", "trades_with", "barley"],
        ["salt", "trades_with", "semi-luxuries like tea and rice"],
        ["salt lakes", "trades_with", "salt"],
        ["shamma", "trades_with", "chang-pa"],
        ["shamma", "trades_with", "rudok"],
        ["sheep", "transports_via", "saddle-bags"],
        ["shepherds", "trades_with", "salt"],
        ["sherpas", "trades_with", "tibetans"],
        ["suraj sen", "supplies", "revenue"],
        ["tarangpurians", "trades_with", "salt"],
        ["thakali traders and family", "supplies", "salt"],
        ["thakali traders and family", "trades_with", "salt"],
        ["thakali traders and family", "trades_with", "tibetans"],
        ["the desert", "depends_on", "salt"],
        ["thugje monastery", "supplies", "tsering samphel"],
        ["tibetan changpas", "transports_via", "salt"],
        ["tibetan partners", "trades_with", "salt"],
        ["tibetans", "supplies", "baggage animals"],
        ["tibetans", "supplies", "salt"],
        ["tibetans", "supplies", "sheep"],
        ["tibetans", "trades_with", "salt"],
        ["tibetans", "trades_with", "sheep"],
        ["tichurong people", "trades_with", "salt"],
        ["traders", "trades_with", "salt"],
        ["traders", "transports_via", "salt"],
        ["zanskaris", "trades_with", "chang-pa"],
        ["zanskaris", "trades_with", "grain"],
        ["zanskaris", "trades_with", "rupshu"],
        ["zanskaris", "trades_with", "salt"]
      ];
      const layerEdges = layerKeys.map(key => {
        const edge = edgesData.find(edge => JSON.stringify([edge.from, edge.relation, edge.to]) === JSON.stringify(key));
        assert(edge, "Original Salt layer link must remain present: " + key.join(" → "));
        return edge.id;
      }).sort();
      const layerNodes = new Set(edgesData.filter(edge => layerEdges.includes(edge.id)).flatMap(edge => [edge.from, edge.to]));
      const neighbourNodes = new Set(graph.getElementById('salt').closedNeighborhood().nodes().map(node => node.id()));
      const neighbourEdges = edgesData.filter(edge => neighbourNodes.has(edge.from) && neighbourNodes.has(edge.to)).map(edge => edge.id);
      const expectedNodes = new Set([...layerNodes, ...neighbourNodes]);
      const expectedEdges = new Set([...layerEdges, ...neighbourEdges]);
      assert.deepEqual([...views.buildPaperView(view).edges].sort(), layerEdges);
      assert.equal(layerNodes.size, 63);
      assert.equal(expectedNodes.size, 74);
      assert.equal(expectedEdges.size, 98);
      assert.deepEqual(graph.nodes('.presentation-focus').map(node => node.id()).sort(), [...expectedNodes].sort());
      assert.deepEqual(graph.edges('.presentation-focus').map(edge => edge.id()).sort(), [...expectedEdges].sort());
      assert(graph.getElementById('tso kar').hasClass('presentation-focus'));
      assert(graph.getElementById('apricots').hasClass('presentation-focus'));
    } else {
      const selected = views.buildPaperView(view);
      assert(selected.nodes.size > 0 && selected.edges.size > 0);
      if (view === 'RUPSHU_TSO_KAR') {
        assert.equal(selected.nodes.size, 48);
        assert.equal(selected.edges.size, 49);
        for (const id of ['assistant commissioner of nyoma', 'pastoral and forest products for goods required by the pastoralists and peasants', 'tibetan government', 'wool of the pastoralists']) {
          assert(graph.getElementById(id).hasClass('presentation-focus'), id);
        }
      }
      assert.deepEqual(graph.nodes('.presentation-focus').map(node => node.id()).sort(), [...selected.nodes].sort());
      assert.deepEqual(graph.edges('.presentation-focus').map(edge => edge.id()).sort(), [...selected.edges].sort());
    }
    assert(graph.elements('.faded').length > 0);
    views.applyFilters(false);
    assert(graph.nodes('.presentation-focus').length > 0, 'filters preserve selected presentation');
  }
  views.clearHighlight();
  assert.equal(JSON.stringify(graph.elements().map(element => element.data())), beforeData);
  assert.equal(JSON.stringify(graph.nodes().map(node => node.position())), beforePositions);
  graph.destroy();
  cy.destroy();
  console.log(`${file}: node/label block collision, sizing, zoom, restoration and data checks passed`);
}
