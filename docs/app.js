"use strict";

// callApi(path, params) comes from api.js (local server or in-browser Python).

// region Helpers
const $ = (selector) => document.querySelector(selector);

const format = (value, decimals = 2) =>
  Number(value).toLocaleString(undefined, { minimumFractionDigits: decimals, maximumFractionDigits: decimals });

const escapeHtml = (text) =>
  String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const labelFor = (name) => name.replace(/_/g, " ");

function formValues(form) {
  return Object.fromEntries(new FormData(form).entries());
}

function debounced(action, delayMs = 150) {
  let timer;
  return () => { clearTimeout(timer); timer = setTimeout(action, delayMs); };
}

const MAX_BLOCK_COUNT = 25;
const OVER_LIMIT_MESSAGE = "nuh uh";

// True if any of the named fields is above the limit, or (with checkSum) if they add up to more than it.
function exceedsBlockLimit(values, keys, checkSum = false) {
  const counts = keys.map((key) => Number(values[key]) || 0);
  const total = counts.reduce((sum, count) => sum + count, 0);
  return counts.some((count) => count > MAX_BLOCK_COUNT) || (checkSum && total > MAX_BLOCK_COUNT);
}

// Wraps each non-empty chunk of rendered HTML in its own result section.
const asSections = (chunks) =>
  chunks.filter(Boolean).map((chunk) => `<section class="result-section">${chunk}</section>`).join("");

// Wraps titled sets of sections ([title, chunks]) in one headed group each.
const asGroups = (groups) =>
  groups.map(([title, chunks]) => `<div class="result-group"><h2 class="group-title">${title}</h2>${asSections(chunks)}</div>`).join("");

function showError(elementId, message) {
  const element = $(elementId);
  element.hidden = !message;
  element.textContent = message || "";
}
// endregion Helpers

// region Tabs
function showTab(name) {
  document.querySelectorAll(".tab").forEach((tab) => tab.classList.toggle("active", tab.dataset.tab === name));
  document.querySelectorAll(".panel").forEach((panel) => panel.classList.toggle("active", panel.id === name));
  if (name === "dataset") loadDataset();
  if (name === "guide") showGuideCards();
}

document.querySelectorAll(".tab").forEach((tab) => tab.addEventListener("click", () => showTab(tab.dataset.tab)));
// endregion Tabs

// region Calculator
function statCard(label, value, sub = "") {
  return `<div class="stat"><div class="label">${label}</div><div class="value">${value}</div><div class="sub">${sub}</div></div>`;
}

function renderStats(data) {
  const { build } = data;
  const perMinute = data.electrodes_per_second * 60;
  const perHour = data.electrodes_per_second * 3600;
  return `<div class="stats">
    ${statCard("Output (bps), all multiblocks", format(data.bps_total), `${format(data.bps_per_multiblock)} per multiblock`)}
    ${statCard("Bees", format(data.bees_total, 0), `${format(data.bees_per_multiblock, 0)} per multiblock`)}
    ${statCard("Electrode lifetime", `${format(data.electrode_lifetime_seconds)} s`, "one electrode")}
    ${statCard("Electrodes / sec", format(data.electrodes_per_second), `${format(perMinute)} / min · ${format(perHour, 0)} / hour`)}
    ${statCard(`Treats / sec (${build.treat})`, format(data.treats_per_second), `${format(data.treats_per_second * 60)} / min · ${format(data.treats_per_second * 3600, 0)} / hour`)}
    ${statCard("Blocks per multiblock", build.total_blocks, `${build.aviaries} aviaries · ${build.overclockers} overclockers · ${build.treaters} treaters`)}
  </div>`;
}

function renderMaterials(data) {
  const roundUp = $("#round-up").checked;
  const show = (amount) => (roundUp ? format(Math.ceil(amount), 0) : format(amount));
  const rows = data.materials.map((m) => `<tr>
    <td>${labelFor(m.material)}</td>
    <td>${show(m.per_second)}</td><td>${show(m.per_second * 60)}</td><td>${show(m.per_second * 3600)}</td></tr>`);
  return `<h2>Materials to keep electrodes replaced</h2>
    <table><tr><th>Material</th><th>Per second</th><th>Per minute</th><th>Per hour</th></tr>${rows.join("")}</table>`;
}

function renderTreatIngredients(data) {
  if (!data.treat_ingredients.length) return "";
  const roundUp = $("#round-up").checked;
  const show = (amount) => (roundUp ? format(Math.ceil(amount), 0) : format(amount));
  const rows = data.treat_ingredients.map((i) => `<tr>
    <td>${escapeHtml(i.ingredient)}</td>
    <td>${show(i.per_second)}</td><td>${show(i.per_second * 60)}</td><td>${show(i.per_second * 3600)}</td></tr>`);
  return `<h2>Base ingredients to craft ${format(data.treats_per_second)} ${escapeHtml(data.build.treat)}s / sec</h2>
    <p class="hint">Intermediate treats are expanded down to their base ingredients; items from vanilla or other mods (and centrifuged honey jelly) are not expanded.</p>
    <table><tr><th>Ingredient</th><th>Per second</th><th>Per minute</th><th>Per hour</th></tr>${rows.join("")}</table>`;
}

function renderTreatResourceBees(data) {
  const supply = data.treat_resource_bees;
  if (!supply.resources.length) return "";
  const optional = (value, decimals = 2) => (value === null ? "–" : format(value, decimals));
  const rows = supply.resources.map((r) => `<tr>
    <td>${escapeHtml(r.resource)}</td><td>${r.bee ? escapeHtml(r.bee) : "no bee source"}</td><td>${escapeHtml(r.source)}</td>
    <td>${format(r.needed_per_second)}</td><td>${optional(r.build_per_second)}</td><td>${optional(r.builds)}</td>
    <td>${optional(r.bees)}</td><td>${optional(r.bees_rounded, 0)}</td></tr>`);
  const notes = supply.resources.filter((r) => r.note)
    .map((r) => `<p class="hint"><strong>${escapeHtml(r.resource)}:</strong> ${escapeHtml(r.note)}</p>`).join("");
  const beeRows = supply.bees_by_bee.map((b) => `<tr>
    <td>${escapeHtml(b.bee)}</td><td>${format(b.bees)}</td><td>${format(b.bees_rounded, 0)}</td></tr>`);
  return `<h2>Bees needed to supply those ingredients</h2>
    <p class="hint">Honey treats come from the bottler (1 honeycomb + 250 mB honey), liquid honey from centrifuged honeycomb, honey jelly from ${data.honey_jelly_route === "imperial" ? "imperial combs" : "honey blocks (1000 mB of honey each, 10% jelly) made from normal bees' honey"}, draconic chunks from 9 draconic dust, and sculk catalysts from a wannabee working a Warden in amber (one catalyst per pick, boosted like a comb). Supply builds are configured like this one, with ${data.stability_upgrades} stability upgrade(s).</p>
    <table><tr><th>Resource</th><th>Bee</th><th>Source</th><th>Needed / sec</th><th>Build output / sec</th><th>Builds</th><th>Bees</th><th>Bees (rounded)</th></tr>${rows.join("")}</table>
    ${notes}</section><section class="result-section"><h2>Bees by species</h2>
    <table><tr><th>Bee</th><th>Bees</th><th>Bees (rounded)</th></tr>${beeRows.join("")}
      <tr><td><strong>Total</strong></td><td><strong>${format(supply.bees_total)}</strong></td><td><strong>${format(supply.bees_rounded_total, 0)}</strong></td></tr></table>`;
}

function renderBeesNeeded(data) {
  const rows = data.bees_needed.map((r) => `<tr>
    <td>${labelFor(r.material)}</td><td>${format(r.needed_per_second)}</td><td>${format(r.items_per_comb_block)}</td>
    <td>${format(r.build_items_per_second)}</td><td>${format(r.builds)}</td><td>${format(r.bees)}</td><td>${format(r.bees_rounded, 0)}</td></tr>`);
  return `<h2>Bees needed to supply those materials</h2>
    <p class="hint">Assumes supply builds configured like this one, each dedicated to one material's bee, with ${data.stability_upgrades} stability upgrade(s).</p>
    <table><tr><th>Material</th><th>Needed / sec</th><th>Items / comb block</th><th>Build items / sec</th><th>Builds</th><th>Bees</th><th>Bees (rounded)</th></tr>${rows.join("")}</table>`;
}

function renderStabilityComparison(data) {
  const materials = Object.keys(data.stability_comparison[0].bees_rounded_by_material);
  const rows = data.stability_comparison.map((r) => `<tr class="${r.upgrades === data.stability_upgrades ? "selected" : ""}">
    <td>${r.upgrades}</td>${materials.map((m) => `<td>${format(r.bees_rounded_by_material[m], 0)}</td>`).join("")}
    <td>${format(r.bees_total)}</td><td>${format(r.bees_rounded_total, 0)}</td></tr>`);
  return `<h2>Bees needed by stability upgrades</h2>
    <p class="hint">Each upgrade adds 15 percentage points to every non-guaranteed output chance (max 4 per centrifuge).</p>
    <table><tr><th>Upgrades</th>${materials.map((m) => `<th>${labelFor(m)}</th>`).join("")}<th>Total bees</th><th>Total (rounded per material)</th></tr>${rows.join("")}</table>`;
}

function renderTreatComparison(data) {
  const best = Math.max(...data.treat_comparison.map((r) => r.bps));
  const rows = data.treat_comparison.map((r) => `<tr class="${r.treat === data.build.treat ? "selected" : ""}">
    <td>${escapeHtml(r.treat)}</td><td>+${format(r.boost * 100, 0)}%</td>
    <td>${format(r.bps)}<span class="bar" style="width:${(r.bps / best) * 120}px"></span></td></tr>`);
  return `<h2>Same split with every treat (per multiblock)</h2>
    <table><tr><th>Treat</th><th>Boost per treater</th><th>Output (bps)</th></tr>${rows.join("")}</table>`;
}

let latestBuild = null;

function renderBuild() {
  if (!latestBuild) return;
  $("#build-results").innerHTML = asGroups([
    ["Overview", [renderStats(latestBuild)]],
    ["Electrodes", [renderMaterials(latestBuild), renderBeesNeeded(latestBuild), renderStabilityComparison(latestBuild)]],
    ["Treats", [renderTreatIngredients(latestBuild), renderTreatResourceBees(latestBuild), renderTreatComparison(latestBuild)]],
  ]);
}

async function refreshBuild() {
  const values = formValues($("#build-form"));
  if (exceedsBlockLimit(values, ["aviaries", "overclockers", "treaters"], true)) {
    latestBuild = null;
    $("#build-results").innerHTML = "";
    showError("#build-error", OVER_LIMIT_MESSAGE);
    return;
  }
  try {
    latestBuild = await callApi("/api/build", values);
    showError("#build-error", "");
    renderBuild();
  } catch (error) {
    showError("#build-error", error.message);
  }
}

const refreshBuildSoon = debounced(refreshBuild);
$("#build-form").addEventListener("input", refreshBuildSoon);
$("#build-form").addEventListener("submit", (event) => event.preventDefault());
$("#round-up").addEventListener("change", renderBuild);

function loadBuildIntoCalculator({ aviaries, overclockers, treaters, treat }) {
  const form = $("#build-form");
  Object.assign(form.elements.aviaries, { value: aviaries });
  Object.assign(form.elements.overclockers, { value: overclockers });
  Object.assign(form.elements.treaters, { value: treaters });
  form.elements.treat.value = treat;
  showTab("calculator");
  refreshBuild();
}
// endregion Calculator

// region Optimizer
const OPTIMIZER_COLUMNS = [
  { key: "aviaries", label: "Aviaries" },
  { key: "overclockers", label: "Overclockers" },
  { key: "treaters", label: "Treaters" },
  { key: "bps", label: "Output (bps)" },
  { key: "electrodes_per_second", label: "Electrodes / sec" },
];
const optimizerSort = { column: "bps", descending: true };

function optimizerHeader() {
  const sortable = OPTIMIZER_COLUMNS.map(({ key, label }) => {
    const arrow = key === optimizerSort.column ? (optimizerSort.descending ? " ▼" : " ▲") : "";
    return `<th class="sortable" data-column="${key}">${label}${arrow}</th>`;
  });
  return `<tr><th>#</th><th>Treat</th>${sortable.join("")}</tr>`;
}

async function refreshOptimizer() {
  try {
    const params = { ...formValues($("#optimizer-form")), sort_by: optimizerSort.column, order: optimizerSort.descending ? "desc" : "asc" };
    const data = await callApi("/api/optimize", params);
    showError("#optimizer-error", "");
    const rows = data.rows.map((r, index) => `<tr class="clickable" data-row="${index}">
      <td>${index + 1}</td><td>${escapeHtml(r.treat)}</td><td>${r.aviaries}</td><td>${r.overclockers}</td>
      <td>${r.treaters}</td><td>${format(r.bps)}</td><td>${format(r.electrodes_per_second)}</td></tr>`);
    $("#optimizer-results").innerHTML = asSections([`<h2>Best builds</h2>
      <p class="hint">${data.matching} matching builds; showing the first ${data.rows.length}. Click a column header to sort, or a row to open it in the calculator.</p>
      <table>${optimizerHeader()}${rows.join("")}</table>`]);
    $("#optimizer-results").querySelectorAll("tr.clickable").forEach((row) =>
      row.addEventListener("click", () => loadBuildIntoCalculator(data.rows[row.dataset.row])));
    $("#optimizer-results").querySelectorAll("th.sortable").forEach((th) =>
      th.addEventListener("click", () => {
        optimizerSort.descending = th.dataset.column === optimizerSort.column ? !optimizerSort.descending : true;
        optimizerSort.column = th.dataset.column;
        refreshOptimizer();
      }));
  } catch (error) {
    showError("#optimizer-error", error.message);
  }
}

const refreshOptimizerSoon = debounced(refreshOptimizer, 300);
$("#optimizer-form").addEventListener("input", refreshOptimizerSoon);
$("#optimizer-form").addEventListener("submit", (event) => event.preventDefault());
// endregion Optimizer

// region Bee Output
const knownBees = new Set();

function renderBeeProduction(data) {
  const rows = data.outputs.map((o) => `<tr>
    <td>${escapeHtml(o.material)}</td><td>${format(o.chance * 100, 0)}%</td>
    <td>${o.amount_min === o.amount_max ? o.amount_min : `${o.amount_min}–${o.amount_max}`}</td>
    <td>${format(o.items_per_comb_block)}</td>
    <td>${format(o.per_second, 3)}</td><td>${format(o.per_second * 60, 3)}</td><td>${format(o.per_second * 3600, 2)}</td></tr>`);
  return `<h2>Overview</h2><div class="stats">
      ${statCard("Comb blocks / sec", format(data.comb_blocks_per_second, 3), `${format(data.comb_blocks_per_second * 60)} / min`)}
      ${statCard("Aviaries", format(data.aviaries, 2), `${format(data.bee_count, 0)} bees`)}
    </div></section><section class="result-section">
    <h2>Expected items from ${escapeHtml(data.bee)}</h2>
    <table><tr><th>Item</th><th>Chance</th><th>Amount</th><th>Items / comb block</th><th>Per second</th><th>Per minute</th><th>Per hour</th></tr>${rows.join("")}</table>`;
}

async function refreshBeeOutput() {
  const values = formValues($("#bee-output-form"));
  if (!values.bee) {
    showError("#bee-output-error", "");
    $("#bee-output-results").innerHTML = '<p class="hint">Pick a bee to see its output.</p>';
    return;
  }
  if (!knownBees.has(values.bee)) {
    showError("#bee-output-error", "");
    $("#bee-output-results").innerHTML = '<p class="hint">No bee matches that name yet; choose one from the list.</p>';
    return;
  }
  if (exceedsBlockLimit(values, ["overclockers", "treaters"])) {
    $("#bee-output-results").innerHTML = "";
    showError("#bee-output-error", OVER_LIMIT_MESSAGE);
    return;
  }
  try {
    const data = await callApi("/api/bee-production", values);
    showError("#bee-output-error", "");
    $("#bee-output-results").innerHTML = asSections([renderBeeProduction(data)]);
  } catch (error) {
    showError("#bee-output-error", error.message);
  }
}

const refreshBeeOutputSoon = debounced(refreshBeeOutput, 200);
$("#bee-output-form").addEventListener("input", refreshBeeOutputSoon);
$("#bee-output-form").addEventListener("submit", (event) => event.preventDefault());
// endregion Bee Output

// region Centrifuge
const CENTRIFUGE_FREE_BLOCKS = 18;

function renderWax(wax) {
  const { centrifuge } = wax;
  const shortfall = wax.processed_blocks_per_second < wax.comb_blocks_per_second;
  const rateRow = (label, perSecond, decimals = 2) => `<tr>
    <td>${label}</td><td>${format(perSecond, decimals)}</td><td>${format(perSecond * 60, decimals)}</td><td>${format(perSecond * 3600, decimals)}</td></tr>`;
  const detailRow = (label, value) => `<tr><td>${label}</td><td>${value}</td></tr>`;
  const status = shortfall
    ? `<span class="error">Too few: ${format(wax.capacity_blocks_per_second)} of ${format(wax.comb_blocks_per_second)} blocks / sec processed</span>`
    : "Keeps up with the supply";
  return `<h2>Rates</h2>
    <table><tr><th>Per</th><th>Second</th><th>Minute</th><th>Hour</th></tr>
      ${rateRow("Comb blocks produced", wax.comb_blocks_per_second)}
      ${rateRow("Comb blocks centrifuged", wax.processed_blocks_per_second)}
      ${rateRow("Wax", wax.wax_per_second)}
      ${rateRow("Wax blocks", wax.wax_blocks_per_second, 3)}
    </table></section><section class="result-section">
    <h2>Setup</h2>
    <table><tr><th>Detail</th><th>Value</th></tr>
      ${detailRow("Centrifuges needed", `<strong>${format(wax.centrifuges_needed, 0)}</strong>`)}
      ${detailRow("Centrifuges you have", `${format(wax.centrifuge_multiblocks, 0)} (${status})`)}
      ${detailRow("Total bees", `${format(wax.total_bees, 0)} (${format(wax.aviary_multiblocks, 0)} aviary multiblock(s) × ${format(wax.bees_per_multiblock, 0)})`)}
      ${detailRow("Centrifuge blocks", `${centrifuge.gearboxes} gearboxes · ${centrifuge.overclockers} overclockers`)}
      ${detailRow("Upgrades", wax.loadout)}
      ${detailRow("One centrifuge", `${format(centrifuge.blocks_per_second)} comb blocks / sec`)}
      ${detailRow("Batch", `${centrifuge.blocks_per_batch} blocks every ${centrifuge.ticks_per_batch} ticks`)}
      ${detailRow("Wax per comb block", format(centrifuge.wax_per_comb_block, 3))}
    </table>`;
}

async function refreshCentrifuge() {
  const values = formValues($("#centrifuge-form"));
  const output = $("#centrifuge-results");
  const blockTotal = (Number(values.gearboxes) || 0) + (Number(values.centrifuge_overclockers) || 0);
  if (blockTotal > CENTRIFUGE_FREE_BLOCKS) {
    output.innerHTML = "";
    showError("#centrifuge-error", `Gearboxes + overclockers is ${blockTotal}; a centrifuge only has ${CENTRIFUGE_FREE_BLOCKS} free blocks.`);
    return;
  }
  if (exceedsBlockLimit(values, ["overclockers", "treaters"])) {
    output.innerHTML = "";
    showError("#centrifuge-error", OVER_LIMIT_MESSAGE);
    return;
  }
  try {
    const wax = await callApi("/api/wax", values);
    showError("#centrifuge-error", "");
    output.innerHTML = asSections([renderWax(wax)]);
  } catch (error) {
    showError("#centrifuge-error", error.message);
  }
}

const refreshCentrifugeSoon = debounced(refreshCentrifuge, 200);
$("#centrifuge-form").addEventListener("input", refreshCentrifugeSoon);
$("#centrifuge-form").addEventListener("submit", (event) => event.preventDefault());
// endregion Centrifuge

// region Dataset
let dataset = null;
let sortColumn = null;
let sortDescending = true;

async function loadDataset() {
  if (dataset) return;
  dataset = await callApi("/api/table");
  renderDataset();
}

function renderDataset() {
  const { overclockers, treaters } = formValues($("#dataset-form"));
  let rows = dataset.rows.filter((row) =>
    (overclockers === "" || row.overclockers === Number(overclockers)) &&
    (treaters === "" || row.treaters === Number(treaters)));
  if (sortColumn) {
    const direction = sortDescending ? -1 : 1;
    rows = [...rows].sort((a, b) => (a[sortColumn] - b[sortColumn]) * direction);
  }
  const header = dataset.columns.map((c) => `<th class="sortable" data-column="${escapeHtml(c)}">${escapeHtml(c)}${c === sortColumn ? (sortDescending ? " ▼" : " ▲") : ""}</th>`);
  const body = rows.map((row) => `<tr>${dataset.columns.map((c) => `<td>${format(row[c], Number.isInteger(row[c]) ? 0 : 2)}</td>`).join("")}</tr>`);
  $("#dataset-results").innerHTML = `<table><tr>${header.join("")}</tr>${body.join("")}</table>`;
  $("#dataset-results").querySelectorAll("th.sortable").forEach((th) =>
    th.addEventListener("click", () => {
      sortDescending = th.dataset.column === sortColumn ? !sortDescending : true;
      sortColumn = th.dataset.column;
      renderDataset();
    }));
}

$("#dataset-form").addEventListener("input", () => dataset && renderDataset());
$("#dataset-form").addEventListener("submit", (event) => event.preventDefault());
// endregion Dataset

// region Guide
// One card per guide. To add one: put <name>_guide.md in this folder and list it here.
const GUIDES = [
  { file: "beginner_guide.md", title: "Beginner's Guide", description: "New to Modular Bees? Start here." },
  { file: "soul_treats_guide.md", title: "Soul Treats Guide", description: "Advanced: optimal hives, treat production and centrifuges, by @zovrah." },
];
let openGuideFile = null;

function showGuideCards() {
  openGuideFile = null;
  $("#guide-cards").hidden = false;
  $("#guide-layout").hidden = true;
  $("#guide-content").innerHTML = "";
  showError("#guide-error", "");
}

// The index on the left: one link per heading below the title, built from the rendered guide.
const guideHeadings = () => [...document.querySelectorAll("#guide-content :is(h2, h3, h4)")];

function buildGuideIndex() {
  const headings = guideHeadings();
  headings.forEach((heading, index) => { heading.id = `guide-section-${index}`; });
  $("#guide-toc").innerHTML = headings.map((heading) =>
    `<a href="#${heading.id}" class="level-${heading.tagName[1]}">${escapeHtml(heading.textContent.replace(/:$/, ""))}</a>`).join("");
  $("#guide-index").hidden = !headings.length;
  $("#guide-search").value = "";
  filterGuideIndex();
  highlightGuideSection();
}

function filterGuideIndex() {
  const query = $("#guide-search").value.trim().toLowerCase();
  const links = [...$("#guide-toc").children];
  links.forEach((link) => { link.hidden = !link.textContent.toLowerCase().includes(query); });
  $("#guide-no-match").hidden = links.some((link) => !link.hidden);
}

// Marks the section being read: the last heading that has come up to the top bar,
// or the last one of all at the bottom of the page, where it may be unable to get that far.
function highlightGuideSection() {
  if (!openGuideFile) return;
  const readingLine = $(".topbar").offsetHeight + 60;
  const atBottom = window.scrollY > 0 && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
  const current = guideHeadings().filter((heading) => atBottom || heading.getBoundingClientRect().top < readingLine).pop();
  [...$("#guide-toc").children].forEach((link) =>
    link.classList.toggle("active", Boolean(current) && link.hash === `#${current.id}`));
}

$("#guide-search").addEventListener("input", filterGuideIndex);
$("#guide-search").addEventListener("keydown", (event) => {
  if (event.key === "Enter") $("#guide-toc a:not([hidden])")?.click();
});
window.addEventListener("scroll", highlightGuideSection, { passive: true });

// The top bar stays on screen (and wraps on small ones); the index and the headings keep clear of it.
new ResizeObserver(() =>
  document.documentElement.style.setProperty("--topbar-height", `${$(".topbar").offsetHeight}px`)).observe($(".topbar"));

// The guides are our own files, so their rendered HTML is trusted (marked does not sanitize).
async function openGuide(file) {
  openGuideFile = file;
  $("#guide-cards").hidden = true;
  $("#guide-layout").hidden = false;
  $("#guide-index").hidden = true;
  window.scrollTo(0, 0);
  try {
    const response = await fetch(file);
    if (!response.ok) throw new Error(`Could not load the guide (${response.status})`);
    const html = marked.parse(await response.text());
    if (openGuideFile !== file) return;   // the reader already left
    $("#guide-content").innerHTML = html;
    buildGuideIndex();
  } catch (error) {
    if (openGuideFile === file) showError("#guide-error", error.message);
  }
}

$("#guide-cards").innerHTML = GUIDES.map((guide) => `<button class="card" type="button" data-file="${escapeHtml(guide.file)}">
  <strong>${escapeHtml(guide.title)}</strong><span>${escapeHtml(guide.description)}</span></button>`).join("");
$("#guide-cards").querySelectorAll(".card").forEach((card) => card.addEventListener("click", () => openGuide(card.dataset.file)));
$("#guide-back").addEventListener("click", showGuideCards);
// endregion Guide

// region Startup
async function start() {
  const meta = await callApi("/api/meta");
  $("#build-form").elements.treat.innerHTML = meta.treats
    .map((t) => `<option value="${escapeHtml(t.name)}">${escapeHtml(t.name)} (+${format(t.boost * 100, 0)}%)</option>`).join("");
  $("#build-form").elements.treat.value = "soul treat";
  const treatOptions = meta.treats.map((t) => `<option value="${escapeHtml(t.name)}">${escapeHtml(t.name)}</option>`).join("");
  $("#optimizer-form").elements.treat.insertAdjacentHTML("beforeend", treatOptions);
  $("#bee-output-form").elements.treat.innerHTML = $("#build-form").elements.treat.innerHTML;
  $("#bee-output-form").elements.treat.value = "none";
  $("#centrifuge-form").elements.treat.innerHTML = $("#build-form").elements.treat.innerHTML;
  $("#centrifuge-form").elements.treat.value = "none";
  const upgradeOptions = Array.from({ length: meta.centrifuge_upgrade_slots + 1 }, (_, count) =>
    `<option value="${count}">${count}${count ? ` (+${format(count * meta.stability_bonus_per_upgrade * 100, 0)}%)` : ""}</option>`).join("");
  $("#build-form").elements.stability_upgrades.innerHTML = upgradeOptions;
  const jellyRouteForm = $("#build-form").elements.honey_jelly_route;
  jellyRouteForm.innerHTML = meta.honey_jelly_routes.map((route) =>
    `<option value="${escapeHtml(route)}">${route === "imperial" ? "imperial bee combs" : "centrifuged honey blocks"}</option>`).join("");
  jellyRouteForm.value = meta.default_honey_jelly_route;
  $("#bee-output-form").elements.stability_upgrades.innerHTML = upgradeOptions;
  const { bees } = await callApi("/api/bees");
  bees.forEach((bee) => knownBees.add(bee));
  $("#bee-list").innerHTML = bees.map((bee) => `<option value="${escapeHtml(bee)}"></option>`).join("");
  refreshBeeOutput();
  refreshCentrifuge();
  refreshBuild();
  refreshOptimizer();
}
start();
// endregion Startup
