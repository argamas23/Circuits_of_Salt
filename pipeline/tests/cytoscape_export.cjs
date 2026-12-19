// Run with: node pipeline/tests/cytoscape_export.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const cytoscape = require('../lib/cytoscape-3.30.4/cytoscape.min.js');

async function check(file, mode, paperView, failure = null, graphWidth = 1200, graphHeight = 800, extraRelations = 0) {
  const html = fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
  const start = html.indexOf('    function addExportPadding(');
  const end = html.indexOf('    function focusSearch(', start);
  assert(start >= 0 && end > start);
  const cy = cytoscape({ headless: true, elements: [
    { data: { id: 'salt', type: 'COMMODITY', bg: '#ffcc00', border: '#ffcc00', circuit: 'Salt anchor' } },
    { data: { id: 'trader', type: 'GROUP', bg: '#8172b2', border: '#8172b2', circuit: 'Social actors' } },
    { data: { id: 'place', type: 'LOCATION', bg: '#55a868', border: '#55a868', circuit: 'Route/place circuits' } },
    { data: { id: 'hidden', type: 'CONCEPT', bg: '#937860', border: '#937860', circuit: 'Hidden circuit' }, classes: 'hidden' },
    { data: { id: 'trade', source: 'salt', target: 'trader', relation: 'trades_with', line: '#2f8f5b' } },
    { data: { id: 'route', source: 'place', target: 'salt', relation: 'connects_to', line: '#2f80c0' } }
  ] });
  for (let i = 0; i < extraRelations; i++) cy.add({ data: { id: 'extra' + i, source: 'salt', target: 'trader', relation: 'relation_' + i, line: '#123456' } });
  if (mode) cy.getElementById('salt').union(cy.getElementById('trader')).addClass('presentation-focus');
  const original = JSON.stringify(cy.elements().map(element => element.data()));
  const positions = JSON.stringify(cy.nodes().map(node => node.position()));
  const text = [];
  const colours = [];
  const downloads = [];
  const canvases = [];
  const draws = [];
  const bitmap = { width: graphWidth, height: graphHeight, closed: false, close() { this.closed = true; } };
  const urls = new Map();
  const revoked = [];
  const timers = [];
  let layoutRuns = 0;
  let pngOptions;
  const context = {
    fillText(value) { text.push(value); },
    fill() { colours.push(this.fillStyle); },
    stroke() { colours.push(this.strokeStyle); },
    drawImage(...args) { draws.push(args); },
    fillRect() {}, strokeRect() {}, beginPath() {}, arc() {}, moveTo() {}, lineTo() {}, closePath() {}
  };
  const document = {
    createElement(tag) {
      if (tag !== 'canvas') return { click() { downloads.push({ name: this.download, url: this.href }); } };
      const canvas = {
        getContext() { return context; },
        toBlob(callback, type) { callback(failure === 'encode' ? null : new Blob(['combined'], { type })); }
      };
      canvases.push(canvas);
      return canvas;
    },
    getElementById(id) {
      if (id === 'core-only') return { checked: true };
      return { value: paperView, selectedIndex: 0, options: [{ text: 'Paper view' }] };
    },
    querySelectorAll() {
      return Array.from(html.matchAll(/class="legend-swatch" style="background:([^\"]+)"[^>]*><\/span>\s*([^<]+)/g), match => ({
        textContent: match[2], querySelector() { return { style: { backgroundColor: match[1] } }; }
      }));
    }
  };
  cy.png = function(options) { pngOptions = options; return new Blob(['graph'], { type: 'image/png' }); };
  const api = new Function('cy', 'document', 'URL', 'requestAnimationFrame', 'setTimeout', 'createImageBitmap',
    'capturePositions', 'restorePositions', 'runExportLayout', 'fitVisible', 'clearHighlight', 'presentationMode',
    html.slice(start, end) + '\nreturn { exportPng };')(
      cy, document,
      { createObjectURL(blob) { const url = 'blob:' + urls.size; urls.set(url, blob); return url; }, revokeObjectURL(url) { revoked.push(url); } },
      callback => callback(), callback => timers.push(callback),
      async () => { if (failure === 'decode') throw new Error('Could not decode graph'); return bitmap; },
      nodes => nodes.map(node => ({ id: node.id(), position: { ...node.position() } })),
      saved => saved.forEach(item => cy.getElementById(item.id).position(item.position)),
      async visible => { layoutRuns++; visible.nodes().positions({ x: 50, y: 50 }); }, () => {}, () => {}, mode
    );
  assert(!html.includes('id="legend-download"'));
  if (failure) {
    await assert.rejects(api.exportPng(), failure === 'decode' ? /Could not decode graph/ : /Could not create the graph PNG/);
    assert.equal(downloads.length, 0);
  } else {
    await api.exportPng();
    const base = 'himalayan-' + (mode ? (mode === 'salt' || mode === 'degree' ? mode + '-neighbours' : mode.toLowerCase()) : paperView === 'ALL' ? 'main-graph' : paperView.toLowerCase()) + '-core';
    assert.deepEqual(downloads.map(item => item.name), [base + '.png']);
    assert.equal(draws.length, 2);
    assert.equal(draws[0][0], bitmap);
    assert.equal(draws[0][2], 0);
    assert.equal(draws[1][0], canvases[0]);
    assert.equal(canvases[1].width, graphWidth);
    assert.equal(canvases[1].height, graphHeight);
    assert.equal(draws[0][1], 0);
    const [, x, y, width, height] = draws[1];
    assert(width <= graphWidth * 0.32 + 1e-9);
    assert(height <= graphHeight * 0.28 + 1e-9);
    assert(Math.abs(width / height - canvases[0].width / canvases[0].height) < 1e-9);
    assert(x > 0 && y > 0);
    assert(x + width < graphWidth && y + height < graphHeight);
    assert(Math.abs(graphWidth - x - width - Math.min(graphWidth, graphHeight) * 0.015) < 1e-9);
    assert(Math.abs(graphHeight - y - height - Math.min(graphWidth, graphHeight) * 0.015) < 1e-9);
    assert(downloads.every(item => urls.get(item.url).type === 'image/png'));
    assert(text.includes('Legend') && text.includes('Node types') && text.includes('Relations'));
    assert(text.includes('PERSON') && text.includes('COMMODITY') && text.includes('CONCEPT'));
    assert(text.includes('RESEARCH FOCUS'));
    assert(text.includes('connects_to') && text.includes('trades_with'));
    assert(!text.some(value => /border|circuit|highlighted|Filtered graph|Node sizes/i.test(value)));
    assert.equal(text.length, 11 + extraRelations);
    assert.equal(canvases[0].height, 100 + Math.max(6, 2 + extraRelations) * 26);
    assert(colours.includes('#ffcc00') && colours.includes('#2f80c0'));
    assert.equal(pngOptions.full, !mode && paperView !== 'ALL');
    timers.forEach(callback => callback());
    assert.deepEqual(revoked, downloads.map(item => item.url));
  }
  assert.equal(bitmap.closed, failure !== 'decode');
  assert.equal(layoutRuns, mode ? 0 : 1);
  assert.equal(cy.nodes('.export-pad').length, 0);
  assert.equal(cy.elements('.paper-export, .overview-export').length, 0);
  assert.equal(JSON.stringify(cy.elements().map(element => element.data())), original);
  assert.equal(JSON.stringify(cy.nodes().map(node => node.position())), positions);
  cy.destroy();
}

(async () => {
  for (const file of ['network_cytoscape.html', 'outputs/network_cytoscape.html']) {
    await check(file, null, 'ALL');
    await check(file, null, 'GOVERNANCE');
    await check(file, 'salt', 'ALL');
    await check(file, 'degree', 'ALL');
    await check(file, 'RUPSHU_TSO_KAR', 'RUPSHU_TSO_KAR');
    await check(file, 'GOVERNANCE', 'GOVERNANCE');
    await check(file, 'salt', 'ALL', null, 6000);
    await check(file, 'salt', 'ALL', null, 6000, 3000, 11);
    await check(file, 'salt', 'ALL', null, 500, 3000);
    await check(file, null, 'GOVERNANCE', 'encode');
    await check(file, null, 'GOVERNANCE', 'decode');
    console.log(`${file}: single PNG, embedded legend geometry, narrow/wide exports, cleanup and unchanged graph checks passed`);
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
