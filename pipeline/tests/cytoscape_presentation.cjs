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
  const api = new Function('cy', 'document', html.slice(start, end) + '\nreturn { showPresentation, updatePresentationScale, clearHighlight, findPresentationOffset };')(cy, document);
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
  cy.destroy();
  console.log(`${file}: node/label block collision, sizing, zoom, restoration and data checks passed`);
}
