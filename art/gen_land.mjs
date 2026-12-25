// Rasterise Natural Earth 1:50m land onto an orthographic grid.
// Usage (see build.sh): node gen_land.mjs <lon0> <lat0> <roll> <step> <out.json>
// Output: { lon0, lat0, roll, step, n, rows: [[c0,c1], ...] per row, places: {id: [x,y]} }
// Coordinates are unit-disc, x right, y down (d3 convention).
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { geoOrthographic, geoPath } from 'd3-geo';
import { feature } from 'topojson-client';

const require = createRequire(import.meta.url);
const [lon0, lat0, roll, step, out] = process.argv.slice(2);
const LON0 = +lon0, LAT0 = +lat0, ROLL = +roll, STEP = +step;

const topo = JSON.parse(readFileSync(require.resolve('world-atlas/land-50m.json'), 'utf8'));
const land = feature(topo, topo.objects.land);
const proj = geoOrthographic().rotate([-LON0, -LAT0, ROLL]).clipAngle(90).scale(1).translate([0, 0]).precision(0.0005);

const ringsOut = [];
let cur = null;
geoPath(proj, {
  moveTo(x, y) { cur = [[x, y]]; ringsOut.push(cur); },
  lineTo(x, y) { cur.push([x, y]); },
  closePath() { if (cur && cur.length) cur.push(cur[0]); },
  arc() {}, rect() {},
})(land);

const N = Math.round(2 / STEP);
const x0 = -1 + STEP / 2, y0 = -1 + STEP / 2;
const edges = [];
for (const r of ringsOut) for (let i = 0; i < r.length - 1; i++) edges.push([r[i], r[i + 1]]);
const rows = [];
for (let row = 0; row < N; row++) {
  const y = y0 + row * STEP;
  const xs = [];
  for (const [a, b] of edges) {
    if ((a[1] <= y && b[1] > y) || (b[1] <= y && a[1] > y)) xs.push(a[0] + ((y - a[1]) / (b[1] - a[1])) * (b[0] - a[0]));
  }
  xs.sort((p, q) => p - q);
  const runs = [];
  for (let k = 0; k + 1 < xs.length; k += 2) {
    const c0 = Math.max(0, Math.ceil((xs[k] - x0) / STEP));
    const c1 = Math.min(N - 1, Math.floor((xs[k + 1] - x0) / STEP));
    if (c1 >= c0) runs.push([c0, c1]);
  }
  rows.push(runs);
}

const P = {
  fra: [8.68, 50.11], swe: [17.14, 60.67], ruh: [46.72, 24.71],
  cai: [31.24, 30.04], dxb: [55.27, 25.20],
};
const places = {};
for (const [k, v] of Object.entries(P)) places[k] = proj(v);

// Graticule lines (every 10 degrees), near side only, as polylines.
const grat = [];
const vis = (lon, lat) => {
  // visible if angular distance from centre < 90
  const D = Math.PI / 180;
  const c = Math.sin(LAT0 * D) * Math.sin(lat * D) + Math.cos(LAT0 * D) * Math.cos(lat * D) * Math.cos((lon - LON0) * D);
  return c > 0.02;
};
for (let lat = -80; lat <= 80; lat += 10) {
  let seg = [];
  for (let lon = -180; lon <= 180; lon += 1) {
    if (vis(lon, lat)) seg.push(proj([lon, lat])); else { if (seg.length > 1) grat.push(seg); seg = []; }
  }
  if (seg.length > 1) grat.push(seg);
}
for (let lon = -180; lon < 180; lon += 10) {
  let seg = [];
  for (let lat = -80; lat <= 80; lat += 1) {
    if (vis(lon, lat)) seg.push(proj([lon, lat])); else { if (seg.length > 1) grat.push(seg); seg = []; }
  }
  if (seg.length > 1) grat.push(seg);
}

writeFileSync(out, JSON.stringify({ lon0: LON0, lat0: LAT0, roll: ROLL, step: STEP, n: N, rows, places, grat }));
console.log('cells', rows.reduce((s, r) => s + r.reduce((t, [a, b]) => t + b - a + 1, 0), 0), 'places', JSON.stringify(places));
