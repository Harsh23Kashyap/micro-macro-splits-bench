import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";
import { readPrefs, writePrefs } from "./prefs";

interface Split {
  name: string;
  claim_id: string;
  official: number;
  null_mean: number;
  null_min: number;
  null_max: number;
  delta_pp: number;
  class: string;
  table1_match: boolean;
  shown: Record<"official" | "non_singleton" | "macro" | "null_mean" | "null_min" | "null_max" | "delta", string>;
}

const PREFS_KEY = "micro-macro-splits-bench";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const $ = <T extends HTMLElement>(sel: string) => document.querySelector<T>(sel)!;

let rendered = false;

function claimText(data: StudyData, id: string): string {
  const c = data.claims.find((x) => x.id === id);
  if (!c) throw new Error(`claim ${id} missing`);
  return c.text;
}

function el<K extends keyof HTMLElementTagNameMap>(tag: K, attrs: Record<string, string> = {}, text?: string): HTMLElementTagNameMap[K] {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
  if (text !== undefined) node.textContent = text;
  return node;
}

const SVG = "http://www.w3.org/2000/svg";
function svg(tag: string, attrs: Record<string, string | number>): SVGElement {
  const node = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  return node;
}

function drawStrip(splits: Split[], margin: number): SVGSVGElement {
  const laneH = 44, labelW = 92, classW = 84, plotW = 300, top = 26;
  const width = labelW + plotW + classW, height = top + laneH * splits.length + 8;
  const span = 1.6;
  const x = (pp: number) => labelW + ((pp + span) / (2 * span)) * plotW;
  const root = svg("svg", { viewBox: `0 0 ${width} ${height}`, role: "img", "aria-labelledby": "strip-title strip-desc", class: "strip" }) as SVGSVGElement;
  const title = svg("title", { id: "strip-title" }); title.textContent = "Draw strip of official splits against random resplits";
  const desc = svg("desc", { id: "strip-desc" });
  desc.textContent = splits.map((s) => `${s.name}: official ${s.shown.official}, resplit mean ${s.shown.null_mean}, range ${s.shown.null_min} to ${s.shown.null_max}, ${s.class}`).join("; ");
  root.append(title, desc);
  const defs = svg("defs", {});
  const pat = svg("pattern", { id: "hatch", width: 4, height: 4, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
  pat.append(svg("line", { x1: 0, y1: 0, x2: 0, y2: 4, class: "hatch-line" }));
  defs.append(pat);
  root.append(defs);
  root.append(svg("rect", { x: x(-margin), y: top - 6, width: x(margin) - x(-margin), height: laneH * splits.length + 4, class: "margin-band" }));
  for (const t of [-margin, 0, margin]) {
    root.append(svg("line", { x1: x(t), y1: top - 6, x2: x(t), y2: top + laneH * splits.length - 2, class: t === 0 ? "axis-zero" : "axis-margin" }));
    const lab = svg("text", { x: x(t), y: 14, class: "axis-label", "text-anchor": "middle" });
    lab.textContent = t === 0 ? "resplit mean" : t > 0 ? `+${margin} point` : `-${margin} point`;
    root.append(lab);
  }
  splits.forEach((s, i) => {
    const cy = top + laneH * i + laneH / 2;
    const g = svg("g", { class: `lane lane-${s.class}`, "data-lane": i });
    g.append(svg("line", { x1: 0, y1: cy + laneH / 2, x2: width, y2: cy + laneH / 2, class: "lane-rule" }));
    const name = svg("text", { x: 0, y: cy + 5, class: "lane-name" }); name.textContent = s.name;
    const lo = (s.null_min - s.null_mean) * 100, hi = (s.null_max - s.null_mean) * 100;
    g.append(name);
    g.append(svg("rect", { x: x(lo), y: cy - 6, width: Math.max(1, x(hi) - x(lo)), height: 12, class: "range" }));
    g.append(svg("line", { x1: x(0), y1: cy - 10, x2: x(0), y2: cy + 10, class: "mean" }));
    const d = x(s.delta_pp);
    g.append(svg("path", { d: `M${d} ${cy - 9} L${d + 9} ${cy} L${d} ${cy + 9} L${d - 9} ${cy} Z`, class: "official" }));
    const cls = svg("text", { x: width, y: cy + 5, "text-anchor": "end", class: "lane-class" }); cls.textContent = s.class;
    g.append(cls);
    root.append(g);
  });
  return root;
}

function sheetFor(s: Split, data: StudyData): HTMLElement {
  const wrap = el("div");
  wrap.append(el("h3", {}, s.name));
  const dl = el("dl", { class: "pair-list" });
  const rows: [string, string][] = [
    ["Official non-singleton share", `${s.shown.official} (${s.shown.non_singleton} of ${s.shown.macro} macro queries)`],
    ["Resplit mean over 50 seeds", s.shown.null_mean],
    ["Resplit range", `${s.shown.null_min} to ${s.shown.null_max}`],
    ["Official minus mean", `${s.shown.delta} points`],
    ["Class under the 1 point margin", s.class],
    ["Table 1 recount", s.table1_match ? "matches the paper" : "does not match the paper"],
  ];
  for (const [k, v] of rows) { dl.append(el("dt", {}, k), el("dd", {}, v)); }
  wrap.append(dl);
  const notes: string[] = [];
  if (s.name === "FB13") notes.push(claimText(data, "C5"));
  if (s.name === "NELL-995") notes.push(claimText(data, "C7") + " This row describes the published test file, not the split behind Table 1.");
  if (s.name === "BioKG") notes.push("Why this split holds more multi-answer queries than chance is not known; its construction steps were not reproduced.");
  for (const n of notes) wrap.append(el("p", { class: "note" }, n));
  wrap.append(el("p", { class: "source" }, `Source: claim ${s.claim_id}, actual local execution.`));
  return wrap;
}

function compareTable(a: Split, b: Split): HTMLTableElement {
  const t = el("table");
  const head = el("tr");
  head.append(el("th", { scope: "col" }, "Measure"), el("th", { scope: "col" }, a.name), el("th", { scope: "col" }, b.name));
  t.append(el("thead")); t.tHead!.append(head);
  const body = el("tbody");
  const fields: [string, (s: Split) => string][] = [
    ["Official share", (s) => s.shown.official],
    ["Non-singleton of macro", (s) => `${s.shown.non_singleton} of ${s.shown.macro}`],
    ["Resplit mean", (s) => s.shown.null_mean],
    ["Resplit range", (s) => `${s.shown.null_min} to ${s.shown.null_max}`],
    ["Difference, points", (s) => s.shown.delta],
    ["Class", (s) => s.class],
  ];
  for (const [label, f] of fields) {
    const tr = el("tr");
    tr.append(el("th", { scope: "row" }, label), el("td", {}, f(a)), el("td", {}, f(b)));
    body.append(tr);
  }
  t.append(body);
  return t;
}

function render(data: StudyData): void {
  if (rendered) return;
  const splits = data.splits as Split[];
  const margin = 1;
  $("#finding").textContent = claimText(data, "C1");
  $("#control").textContent = claimText(data, "C2");
  $("#example").textContent = "BioKG is the saved example opened in the bench below.";
  $("#repro").textContent = claimText(data, "C6");
  $("#repro-miss").textContent = claimText(data, "C7");
  $("#ext-result").textContent = `${claimText(data, "C1")} ${claimText(data, "C3")}`;
  $("#ext-fb13").textContent = claimText(data, "C5");
  $("#ext-check").textContent = `${claimText(data, "C8")} ${claimText(data, "C9")}`;
  $("#mech").textContent = claimText(data, "C4");
  const limits = $("#limits");
  for (const text of [
    "Seven benchmarks is a small count, so the pattern may not hold for others.",
    "The 1 point margin was fixed after seeing the development deltas; it is wide against the resplit spread on the larger benchmarks.",
    claimText(data, "C10"),
    "The paper was read at quick depth, with the reference pages skimmed.",
  ]) limits.append(el("li", {}, text));
  const ev = $("#evidence") as HTMLTableElement;
  const h = el("tr");
  for (const c of ["Benchmark", "Official share", "Non-singleton of macro", "Resplit mean", "Range", "Difference, points", "Class"]) h.append(el("th", { scope: "col" }, c));
  ev.append(el("thead")); ev.tHead!.append(h);
  const tb = el("tbody");
  for (const s of splits) {
    const tr = el("tr");
    tr.append(el("th", { scope: "row" }, s.name));
    for (const v of [s.shown.official, `${s.shown.non_singleton} of ${s.shown.macro}`, s.shown.null_mean, `${s.shown.null_min} to ${s.shown.null_max}`, s.shown.delta, s.class]) tr.append(el("td", {}, v));
    tb.append(tr);
  }
  ev.append(tb);
  $("#checks").textContent = `${claimText(data, "C8")} ${claimText(data, "C9")}`;

  const stripHost = $("#strip");
  const strip = drawStrip(splits, margin);
  stripHost.append(strip);
  const lanes = [...strip.querySelectorAll<SVGGElement>(".lane")];
  const playBtn = $<HTMLButtonElement>("#play"), pauseBtn = $<HTMLButtonElement>("#pause"), playState = $("#playstate");
  if (reducedMotion.matches) { playBtn.hidden = true; playState.textContent = "all lanes shown"; }
  const playback = new Playback(lanes.length, 450, (i) => lanes.forEach((g, j) => g.classList.toggle("dim", j > i)), (st) => {
    playState.textContent = st === "playing" ? "drawing" : st;
    pauseBtn.hidden = st !== "playing";
    playBtn.textContent = st === "paused" ? "Resume drawing" : "Draw the lanes in order";
    if (st === "done") lanes.forEach((g) => g.classList.remove("dim"));
  });
  playBtn.addEventListener("click", () => {
    if (playState.textContent === "done" || playState.textContent === "ready") playback.reset();
    playback.play();
  });
  pauseBtn.addEventListener("click", () => playback.pause());

  const prefs = readPrefs(PREFS_KEY, { main: "BioKG", compare: "FB15K" });
  const names = splits.map((s) => s.name);
  const state = { main: names.includes(prefs.main) ? prefs.main : "BioKG", compare: names.includes(prefs.compare) ? prefs.compare : "FB15K" };
  const pick = $("#pick-main");
  for (const s of splits) {
    const id = `pick-${s.name.replace(/[^A-Za-z0-9]/g, "")}`;
    const input = el("input", { type: "radio", name: "split", id, value: s.name });
    (input as HTMLInputElement).checked = s.name === state.main;
    const label = el("label", { for: id, class: `pick pick-${s.class}` });
    label.append(input, el("span", { class: "pick-name" }, s.name), el("span", { class: "pick-class" }, s.class));
    pick.append(label);
    input.addEventListener("change", () => { state.main = s.name; update(); });
  }
  const sel = $<HTMLSelectElement>("#pick-compare");
  for (const s of splits) sel.append(el("option", { value: s.name }, s.name));
  sel.value = state.compare;
  sel.addEventListener("change", () => { state.compare = sel.value; update(); });

  function update(): void {
    const a = splits.find((s) => s.name === state.main)!, b = splits.find((s) => s.name === state.compare)!;
    const sheet = $("#sheet"); sheet.replaceChildren(sheetFor(a, data));
    $("#compare-table").replaceChildren(compareTable(a, b));
    lanes.forEach((g, j) => g.classList.toggle("selected", splits[j].name === a.name));
    writePrefs(PREFS_KEY, state);
  }
  update();

  $("#open-example").addEventListener("click", () => {
    const bio = document.querySelector<HTMLInputElement>("#pick-BioKG");
    if (bio) { bio.checked = true; state.main = "BioKG"; update(); }
  });

  $("#export").addEventListener("click", () => {
    const chosen = [...new Set([state.main, state.compare])].map((n) => splits.find((s) => s.name === n)!);
    const cards = chosen.map((s) => ({ name: s.name, claim_id: s.claim_id, official: s.official, null_mean: s.null_mean, null_min: s.null_min, null_max: s.null_max, delta_pp: s.delta_pp, class: s.class, table1_match: s.table1_match, shown: s.shown }));
    const file = `split-card-${chosen.map((s) => s.name.replace(/[^A-Za-z0-9]/g, "")).join("-vs-")}.json`;
    downloadJson(file, { kind: "split-card", margin_pp: margin, source_sha256: data.source_sha256, cards }, data, ["C1", ...chosen.map((s) => s.claim_id)]);
    $("#export-note").textContent = `Saved ${file}. Check it with python3 tools/check_export.py ${file}`;
  });
  rendered = true;
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = await loadData();
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
