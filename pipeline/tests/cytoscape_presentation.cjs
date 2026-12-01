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
  const api = new Function('cy', 'document', html.slice(start, end) + '\nreturn { showPresentation, updatePresentationScale, clearHighlight };')(cy, document);
  const original = JSON.stringify(cy.nodes().map(n => n.data()));
  for (const mode of ['salt', 'degree']) {
    api.showPresentation(mode);
    assert.equal(cy.nodes('.presentation-focus').length, 2);
    assert(cy.getElementById('other').hasClass('faded'));
    for (const zoom of [0.12, 0.25, 0.5, 1]) {
      cy.zoom(zoom);
      api.updatePresentationScale();
      for (const node of cy.nodes('.presentation-focus')) {
        assert(parseFloat(node.style('font-size')) * zoom >= 13 - 1e-6);
        assert(parseFloat(node.style('width')) * zoom >= 14 - 1e-6);
      }
      assert(parseFloat(cy.getElementById('salt').style('width')) * zoom >= 22 - 1e-6);
    }
    api.clearHighlight();
    assert.equal(cy.nodes('.presentation-focus, .faded').length, 0);
    assert.equal(parseFloat(cy.getElementById('salt').style('width')), 20);
    assert.equal(parseFloat(cy.getElementById('salt').style('font-size')), 13);
    assert.equal(JSON.stringify(cy.nodes().map(n => n.data())), original);
  }
  cy.destroy();
  console.log(`${file}: presentation sizing, zoom, reset and data checks passed`);
}
