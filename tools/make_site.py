"""DisplayGalmuri's homepage built like Kkomi Pen Mono's (Lumi 2026-12-04): a sticky header with the controls
(weight, pixels per dot, LED or lit dots only, colours), tabs for the preview, the characters by block, the 11,172
Hangul syllables, the hanja, the 평자, the ligatures and the CSS, the long lists drawn a screen at a time. The
character lists and names come from the built font's cmap.
usage: make_site.py DisplayGalmuri.ttf OUT.html FONT_DIR   (FONT_DIR: where the two woff2 files are, from the page)"""
import sys, json, unicodedata
from fontTools.ttLib import TTFont
import page_chars_blocks as PB

font, out, fdir = sys.argv[1], sys.argv[2], sys.argv[3].rstrip("/")
tt = TTFont(font); cm = tt.getBestCmap()
ver = tt["name"].getDebugName(5).replace("Version ", "")
ver = f"{int(float(ver))}.{ver.split('.')[1][1]}.{int(ver.split('.')[1][2:])}" if "." in ver else ver
groups = PB.groups(cm)
HAN = {"CJK 통합 한자", "CJK 호환 한자"}
blocks = [[n, cps] for n, cps in groups if n not in HAN and n != "한글 음절"]
hanja = [c for n, cps in groups if n in HAN for c in cps]
names = {str(c): unicodedata.name(chr(c), "") for n, cps in blocks for c in cps}
names = {k: v for k, v in names.items() if v}
LIGS = ["->", "<-", "<->", "-->", "<--", "=>", "<=>", "==>", "<==", "==", "===", "!=", "!==", "<=", ">="]
ORDER = ["보통 0처럼", "오른쪽 위부터 / - /", "왼쪽 위부터 한 획", "오른쪽 위부터 한 획", "오른쪽 위부터 한 획", "왼쪽 위부터 한 획",
         "왼쪽 위부터 \\ | /", "오른쪽 위부터 한 획", "가운데 위부터 / \\ | \\ /", "왼쪽 위부터 >, 다음에 - |",
         "왼쪽 아래부터 고리, 다음에 가운데 세로획", "왼쪽 위부터 쭉, 다음에 사선", "왼쪽 위부터, 다음에 사선",
         "왼쪽 위부터 _ | \\ /", "왼쪽 위부터 _ | \\", "왼쪽 위부터 - | / |"]
DATA = {"blocks": blocks, "hanja": hanja, "ligs": LIGS, "order": ORDER, "total": len([c for c in cm if c > 0x20])}

PAGE = r"""<title>DisplayGalmuri</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
/* LAYOUT: one dark LED room. A sticky header holds the controls and the tabs, each tab one section below it */
@font-face { font-family: "DG LED"; src: url("@FDIR@/DisplayGalmuriLED.woff2") format("woff2"); font-weight: 100 900; font-display: block; }
@font-face { font-family: "DG"; src: url("@FDIR@/DisplayGalmuri.woff2") format("woff2"); font-weight: 100 900; font-display: block; }
:root {
  color-scheme: dark;
  --bg: #141210; --panel: #1f1c19; --line: #3a352f; --fg: #ece6dc; --muted: #a59d91; --amber: #ffa828; --on-amber: #141210;
  --lit: #ffa828; --unlit: #3a2618; --board: #120e0b;
  --fam: "DG LED"; --w: 400; --k: 2;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.6 "Pretendard Variable", Pretendard, system-ui, sans-serif;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 0 48px; }
button, input, select, textarea { font-family: inherit; }
a { color: var(--amber); }
.wrap { max-width: 1100px; margin: 0 auto; display: flex; flex-direction: column; gap: 20px; }
/* (every glyph on the page: the LED or the plain font, the chosen weight, the lit colour, the unlit dots from the palette) */
.d { font-family: var(--fam), monospace; font-weight: var(--w); color: var(--lit); font-palette: --custom; }
.sz { font-size: calc(var(--k) * 14.55px); line-height: calc(var(--k) * 16px); }
header { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); padding-block: 14px 10px; border-bottom: 1px solid var(--line); display: flex; flex-direction: column; gap: 10px; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg); }
h1 { margin: 0; font-size: 43.65px; line-height: 48px; font-weight: var(--w); }
.sub { color: var(--muted); font-size: 14px; }
.controls { display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: center; font-size: 14px; }
.controls label { display: flex; gap: 8px; align-items: center; }
.controls input[type=range] { width: 130px; accent-color: var(--amber); }
input[type=color] { width: 34px; height: 26px; border: 1px solid var(--line); border-radius: 6px; background: none; padding: 1px; }
.num { font-variant-numeric: tabular-nums; min-width: 3ch; display: inline-block; }
nav { display: flex; flex-wrap: wrap; gap: 6px; }
nav button, .seg button { font: inherit; font-size: 14px; border: 1px solid var(--line); background: var(--panel); color: var(--fg); border-radius: 999px; padding: 3px 12px; cursor: pointer; }
nav button[aria-selected=true], .seg button[aria-pressed=true] { background: var(--amber); color: var(--on-amber); border-color: var(--amber); }
.seg { display: flex; flex-wrap: wrap; gap: 4px; }
button:focus-visible, input:focus-visible, textarea:focus-visible, select:focus-visible { outline: 2px solid var(--amber); outline-offset: 2px; }
section { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 18px; display: flex; flex-direction: column; gap: 12px; min-width: 0; }
h2 { margin: 0; font-size: 18px; font-weight: 600; }
h3 { margin: 6px 0 0; font-size: 14px; font-weight: 600; color: var(--muted); }
p { margin: 0; max-width: 70ch; }
.note { color: var(--muted); font-size: 13px; }
.board { background: var(--board); border-radius: 6px; padding: 12px; overflow-x: auto; }
.board pre { margin: 0; white-space: pre; }
textarea { width: 100%; min-height: 110px; resize: vertical; background: var(--bg); color: var(--fg); border: 1px solid var(--line); border-radius: 8px; padding: 10px; font: 14px/1.5 ui-monospace, monospace; }
.ramp { display: flex; flex-direction: column; gap: 2px; }
.ramp div { display: flex; gap: 14px; align-items: center; white-space: pre; }
.ramp .lab { color: var(--muted); font-size: 12px; width: 3ch; flex: none; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(52px, 1fr)); gap: 2px; content-visibility: auto; contain-intrinsic-size: auto 400px; }
.c { background: var(--board); border: 1px solid var(--line); border-radius: 4px; display: flex; flex-direction: column; align-items: center; padding: 4px 0 2px; min-width: 0; }
.c .g { font-size: 29.1px; line-height: 32px; white-space: pre; }
.c .u { font-size: 10px; color: var(--muted); }
.vs { contain: strict; height: 70vh; overflow-y: auto; position: relative; border: 1px solid var(--line); border-radius: 8px; background: var(--bg); }
.vs .sp { position: relative; }
.vs .row { position: absolute; left: 0; right: 0; display: grid; gap: 2px; padding: 0 2px; }
.jump { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; font-size: 14px; }
select, input[type=number] { font: inherit; background: var(--bg); color: var(--fg); border: 1px solid var(--line); border-radius: 6px; padding: 3px 6px; }
button.small { font: inherit; font-size: 13px; border: 1px solid var(--line); background: var(--panel); color: var(--fg); border-radius: 6px; padding: 3px 10px; cursor: pointer; }
.digits { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; }
.digit { background: var(--board); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; display: flex; gap: 14px; align-items: center; min-width: 0; }
.digit .g { font-size: 58.2px; line-height: 64px; }
.digit b { font-weight: 600; } .digit small { display: block; color: var(--muted); font-size: 12px; }
.ligs { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 10px; }
.lig { background: var(--board); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; display: flex; flex-direction: column; gap: 4px; }
.lig .g { font-size: 43.65px; line-height: 48px; white-space: pre; }
.lig .off { font-variant-ligatures: none; font-feature-settings: "liga" 0, "calt" 0; opacity: .55; }
pre.css { background: var(--bg); border: 1px solid var(--line); border-radius: 8px; padding: 12px; overflow-x: auto; font: 13px/1.5 ui-monospace, monospace; margin: 0; }
</style>
<style id="pal">@font-palette-values --custom { font-family: "DG LED"; override-colors: 0 #3a2618; }</style>
<div class="wrap">
<header>
  <div><h1 class="d">DisplayGalmuri</h1>
  <div class="sub">갈무리의 화소를 둥근 점으로 다시 그린 도트 매트릭스 폰트 · @VER@ · <a href="https://github.com/dj-lumiere/display-galmuri/releases/latest">내려받기</a> · <a href="https://github.com/dj-lumiere/display-galmuri">GitHub</a> · SIL OFL 1.1</div></div>
  <div class="controls">
    <label>굵기 <input id="w" type="range" min="100" max="900" step="10" value="400"><span class="num" id="wv">400</span></label>
    <label>점 하나 = <input id="k" type="range" min="1" max="6" step="1" value="2"><span class="num" id="kv">2</span>화소</label>
    <div class="seg" role="group" aria-label="판"><button id="mLed" aria-pressed="true">LED</button><button id="mPlain" aria-pressed="false">켜진 점만</button></div>
  </div>
  <div class="controls">
    <div class="seg" role="group" aria-label="색 조합" id="presets"></div>
    <label>켜진 점 <input id="cLit" type="color" value="#ffa828"></label>
    <label>꺼진 점 <input id="cUnlit" type="color" value="#3a2618"></label>
    <label>바탕 <input id="cBg" type="color" value="#120e0b"></label>
  </div>
  <nav id="tabs"></nav>
</header>
<main id="main"></main>
</div>
<script>
const DATA = @DATA@;
const UNAMES = @NAMES@;
const PZN = "마 미 모 무 나 니 노 누 타 티 토 투 카 키 코 쿠".split(" ");
const PRESETS = [
  { name: "호박색", lit: "#ffa828", unlit: "#3a2618", bg: "#120e0b" }, { name: "녹색", lit: "#5aff8c", unlit: "#12301c", bg: "#08100b" },
  { name: "빨강", lit: "#ff463c", unlit: "#381414", bg: "#0e0808" }, { name: "흰 글자 파랑 판", lit: "#f4f6ff", unlit: "#1c2c66", bg: "#101a44" },
  { name: "종이", lit: "#1e1e1e", unlit: "#d4d2cc", bg: "#f4f3ee" }];
const $ = (s, r = document) => r.querySelector(s);
const el = (t, a = {}, ...ch) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) { if (k === "class") e.className = v; else if (k === "style") e.style.cssText = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v); } e.append(...ch); return e; };
const hex = c => "U+" + c.toString(16).toUpperCase().padStart(4, "0");
const ch = c => String.fromCodePoint(c);
const root = document.documentElement;
let led = true, pending = false;
// (one restyle per frame: a slider sends many input events a frame)
function applySoon() { if (!pending) { pending = true; requestAnimationFrame(() => { pending = false; apply(); }); } }
function apply() {
  const w = $("#w").value, k = $("#k").value, lit = $("#cLit").value, unlit = $("#cUnlit").value, bg = $("#cBg").value;
  $("#wv").textContent = w; $("#kv").textContent = k;
  root.style.setProperty("--w", w); root.style.setProperty("--k", k); root.style.setProperty("--fam", led ? '"DG LED"' : '"DG"');
  root.style.setProperty("--lit", lit); root.style.setProperty("--board", bg);
  $("#pal").textContent = `@font-palette-values --custom { font-family: "DG LED"; override-colors: 0 ${unlit}; }`;
  const css = $("#cssOut"); if (css) css.textContent = cssText();
}
function cssText() {
  return `@font-face {\n  font-family: "DisplayGalmuri LED";\n  src: url("DisplayGalmuriLED.woff2") format("woff2");\n  font-weight: 100 900;\n}\n@font-palette-values --my-led {\n  font-family: "DisplayGalmuri LED";\n  override-colors: 0 ${$("#cUnlit").value};   /* 꺼진 점 */\n}\n.display {\n  font-family: "DisplayGalmuri LED";\n  font-palette: --my-led;\n  font-weight: ${$("#w").value};\n  color: ${$("#cLit").value};               /* 켜진 점 */\n  background: ${$("#cBg").value};\n  font-size: ${(14.55 * $("#k").value).toFixed(2)}px;      /* 점 하나 = ${$("#k").value}화소 */\n  line-height: calc(1em * 1600 / 1455);  /* 16점 */\n}`;
}
["w", "k", "cLit", "cUnlit", "cBg"].forEach(id => $("#" + id).addEventListener("input", () => {
  if (id.startsWith("c")) for (const b of $("#presets").children) b.setAttribute("aria-pressed", "false");
  applySoon();
}));
PRESETS.forEach((p, i) => $("#presets").append(el("button", { "aria-pressed": String(i === 0), onclick: e => {
  $("#cLit").value = p.lit; $("#cUnlit").value = p.unlit; $("#cBg").value = p.bg;
  for (const b of $("#presets").children) b.setAttribute("aria-pressed", String(b === e.currentTarget)); apply(); } }, p.name)));
const mode = v => { led = v; $("#mLed").setAttribute("aria-pressed", v); $("#mPlain").setAttribute("aria-pressed", !v); apply(); };
$("#mLed").addEventListener("click", () => mode(true)); $("#mPlain").addEventListener("click", () => mode(false));

const SAMPLE = `다람쥐 헌 쳇바퀴에 타고파. Hello, World!
def f(x): return x != y and a -> b  # 한글 주석
すべての人間は、生まれながらにして自由 驛 處
┌──┬──┐ ╔══╦══╗ ░▒▓█ ÀÉñü ±×÷ 0123
평자 ` + [...Array(16).keys()].map(v => ch(0xF100 + v)).join("") + ` = 0x0123456789ABCDEF`;
const RAMP = "DisplayGalmuri 갈무리 0123";
// a grid that draws only the rows on screen
function virtualGrid(total, cellOf, opts = {}) {
  const box = el("div", { class: "vs" }), sp = el("div", { class: "sp" }); box.append(sp);
  const cw = opts.cw || 64, chh = opts.ch || 60; let cols = 1; const drawn = new Map();
  function layout() { cols = Math.max(1, Math.floor((box.clientWidth - 4) / cw)); sp.style.height = Math.ceil(total / cols) * chh + "px"; drawn.forEach(r => r.remove()); drawn.clear(); draw(); }
  function draw() {
    const r0 = Math.max(0, Math.floor(box.scrollTop / chh) - 4), r1 = Math.min(Math.ceil(total / cols), Math.ceil((box.scrollTop + box.clientHeight) / chh) + 4);
    for (const [r, n] of drawn) if (r < r0 || r >= r1) { n.remove(); drawn.delete(r); }
    for (let r = r0; r < r1; r++) {
      if (drawn.has(r)) continue;
      const row = el("div", { class: "row", style: `top:${r * chh}px;height:${chh - 2}px;grid-template-columns:repeat(${cols},1fr)` });
      for (let i = r * cols; i < Math.min(total, (r + 1) * cols); i++) row.append(cellOf(i));
      sp.append(row); drawn.set(r, row);
    }
  }
  box.addEventListener("scroll", () => requestAnimationFrame(draw), { passive: true });
  new ResizeObserver(layout).observe(box);
  box.goTo = i => { box.scrollTop = Math.floor(i / cols) * chh; };
  return box;
}
const cell = (c, name) => el("div", { class: "c", title: hex(c) + (name ? " " + name : "") }, el("span", { class: "g d" }, ch(c)), el("span", { class: "u" }, hex(c).slice(2)));
const VIEWS = {
  preview() {
    const out = el("pre", { class: "d sz" }), t = el("textarea", { spellcheck: "false", "aria-label": "표시할 글" });
    t.value = SAMPLE; out.textContent = SAMPLE; t.addEventListener("input", () => { out.textContent = t.value; });
    const r = el("div", { class: "ramp" });
    for (let w = 100; w <= 900; w += 100) r.append(el("div", {}, el("span", { class: "lab" }, String(w)), el("span", { class: "d", style: `font-weight:${w};font-size:29.1px;line-height:32px` }, RAMP)));
    return el("section", {}, el("h2", {}, "미리보기"), el("p", { class: "note" }, "아래 글을 고치면 판에 바로 나옵니다. 위의 굵기·크기·판·색이 함께 반영됩니다."),
      t, el("div", { class: "board" }, out), el("h2", {}, "굵기 100 ~ 900"), el("div", { class: "board" }, r));
  },
  chars() {
    const s = el("section", {}, el("h2", {}, "한글·한자가 아닌 글자"));
    let n = 0;
    for (const [name, cps] of DATA.blocks) {
      n += cps.length; const g = el("div", { class: "grid" });
      for (const c of cps) g.append(cell(c, UNAMES[c]));
      s.append(el("h3", {}, `${name} · ${cps.length.toLocaleString()}자`), g);
    }
    s.children[0].after(el("p", { class: "note" }, `블록별 ${n.toLocaleString()}자. 폰트 전체는 ${DATA.total.toLocaleString()}자입니다. 칸에 마우스를 올리면 유니코드 이름이 나옵니다.`));
    return s;
  },
  hangul() {
    const box = virtualGrid(11172, i => cell(0xAC00 + i, ""), { cw: 60, ch: 60 });
    const sel = el("select");
    "가까나다따라마바빠사싸아자짜차카타파하".split("").forEach(x => sel.append(el("option", { value: x.charCodeAt(0) - 0xAC00 }, x)));
    sel.addEventListener("change", () => box.goTo(+sel.value));
    return el("section", {}, el("h2", {}, "한글 11,172자"), el("p", { class: "note" }, "현대 한글 음절 전체입니다. 보이는 줄만 그립니다."),
      el("div", { class: "jump" }, el("label", {}, "초성으로 이동 ", sel)), box);
  },
  hanja() {
    const H = DATA.hanja;
    const box = virtualGrid(H.length, i => cell(H[i], ""), { cw: 60, ch: 60 });
    const num = el("input", { type: "text", placeholder: "한자 또는 U+", style: "width:12ch" });
    const go = () => { const v = num.value.trim(); const c = /^u\+/i.test(v) ? parseInt(v.slice(2), 16) : v.codePointAt(0); const i = H.indexOf(c); if (i >= 0) box.goTo(i); };
    return el("section", {}, el("h2", {}, `한자 ${H.length.toLocaleString()}자`), el("p", { class: "note" }, "갈무리14의 한자를 점으로 옮겼습니다(CJK 통합 한자와 호환 한자). 보이는 줄만 그립니다."),
      el("div", { class: "jump" }, num, el("button", { class: "small", onclick: go }, "찾기")), box);
  },
  pz() {
    const g = el("div", { class: "digits" });
    for (let v = 0; v < 16; v++) g.append(el("div", { class: "digit" }, el("span", { class: "g d" }, ch(0xF100 + v)),
      el("div", {}, el("b", {}, `${v.toString(16).toUpperCase()} · ${PZN[v]}`), el("small", {}, hex(0xF100 + v)), el("small", {}, DATA.order[v]))));
    return el("section", {}, el("h2", {}, "평자"),
      el("p", {}, "16진 숫자입니다(반각, U+F100~F10F). 8~F는 0~7의 모양을 뒤집거나 돌려 세로획에 붙인 것이라, 어느 숫자에 획을 더해도 다른 숫자가 되지 않습니다. 모든 숫자가 두 획 안에 쓰입니다."), g);
  },
  ligs() {
    const g = el("div", { class: "ligs" });
    for (const s of DATA.ligs) g.append(el("div", { class: "lig" }, el("span", { class: "g d" }, s), el("span", { class: "g d off" }, s), el("small", { class: "note" }, `${s} · ${s.length}칸`)));
    return el("section", {}, el("h2", {}, "코딩 리거처"),
      el("p", {}, "위가 리거처, 아래(흐린 것)가 낱글자입니다. 리거처는 원래 글자 수만큼의 칸을 차지해서 열이 어긋나지 않습니다. liga와 calt로 켜집니다."), g);
  },
  css() {
    const pre = el("pre", { class: "css", id: "cssOut" }); pre.textContent = cssText();
    const msg = el("span", { class: "note", "aria-live": "polite" });
    const copy = el("button", { class: "small", onclick: () => navigator.clipboard.writeText(pre.textContent).then(() => { msg.textContent = "복사했습니다"; },
      () => { const r = document.createRange(); r.selectNodeContents(pre); const s = getSelection(); s.removeAllRanges(); s.addRange(r); msg.textContent = "선택했습니다. Ctrl+C로 복사하세요"; }) }, "CSS 복사");
    return el("section", {}, el("h2", {}, "CSS로 쓰기"),
      el("p", {}, "켜진 점은 color를, 꺼진 점은 팔레트 색 0번을 따릅니다. 아래는 지금 고른 굵기·크기·색입니다. 컬러 폰트를 그리지 않는 프로그램(대부분의 터미널)에서는 DisplayGalmuri(켜진 점만)를 쓰세요."),
      pre, el("div", { class: "jump" }, copy, msg));
  },
};
const TABS = { preview: "미리보기", chars: "한글·한자가 아닌 글자", hangul: "한글", hanja: "한자", pz: "평자", ligs: "리거처", css: "CSS" };
const made = {};
function show(k) {
  if (!VIEWS[k]) k = "preview";
  for (const b of $("#tabs").children) b.setAttribute("aria-selected", String(b.dataset.k === k));
  $("#main").replaceChildren(made[k] || (made[k] = VIEWS[k]())); apply();
}
for (const k of Object.keys(VIEWS)) $("#tabs").append(el("button", { "data-k": k, onclick: () => { location.hash = k; } }, TABS[k]));
addEventListener("hashchange", () => show(location.hash.slice(1)));
show(location.hash.slice(1));
</script>
"""
page = (PAGE.replace("@FDIR@", fdir).replace("@VER@", ver)
        .replace("@DATA@", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
        .replace("@NAMES@", json.dumps(names, ensure_ascii=False, separators=(",", ":"))))
if out.endswith("index.html") and "/display-galmuri/" in out:
    # (the repository's page is a whole document of its own, served by GitHub Pages)
    page = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + page.replace("<div class=\"wrap\">", "</head>\n<body>\n<div class=\"wrap\">", 1) + "</body>\n</html>\n")
open(out, "w", encoding="utf8").write(page)
print(out, len(page), "bytes,", ver, len(blocks), "blocks", len(hanja), "hanja", len(names), "names")
