// The first two singleton masses vary. Refinement always splits off +1.
class CMPartition extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({mode: "open"});
    root.innerHTML = `
<style>
  * { box-sizing:border-box }
  :host { display:block; margin:1.3rem 0; color:#142e34; font:16px/1.45 system-ui,sans-serif }
  section { background:#fbfbf8; border:1px solid #aec5c1; border-radius:12px; padding:clamp(10px,3%,26px) }
  header, .actions, .numbers, .labels { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:6px }
  h3 { font: bold 1.3em Georgia,serif; margin:0 }
  button { font:inherit; font-weight:600; cursor:pointer; color:#005951; background:white; border:1px solid #699b92; padding:7px 10px; min-height:44px; border-radius:6px }
  button:enabled:hover { background:#e0f3ee; color:#14383b }
  button:focus-visible { outline:3px solid #99530b; outline-offset:2px }
  button:disabled { color:#566565; background:#edf0ed; border-color:#ccd6d2; cursor:default }
  #reset { background:transparent; text-decoration:underline; border:none }
  #split, button[aria-pressed=true] { color:white; background:#00695f }
  .actions button { flex:auto }
  .cells { display:grid; grid-template-columns:repeat(var(--count),minmax(0,1fr)); gap:3px; margin:16px 0 }
  .cell { text-align:center; padding:8px 0; background:#17353c; color:white; border-radius:5px; font-variant-numeric:tabular-nums }
  .pair { background:#624922 }
  .tail { color:#005c53; background:#d5eeea; border:1px solid #00695f }
  strong { display:block; font-size:1.25em }
  p { margin:12px 0 }
  .balance { display:flex; background:#e6ecea; margin:6px 0; height:18px; position:relative }
  .balance::after { content:""; position:absolute; left:50%; inset-block:-4px; border-left:2px solid #142e34 }
  #minus { background:repeating-linear-gradient(120deg,#007469 0 5px,#37968c 5px 8px); margin-left:auto }
  #plus { background:#17353c; margin-right:auto }
  .labels { font-size:.91em }
  .numbers { border-bottom:1px solid #b4c9c5; padding:10px 0 }
  #feedback { margin-bottom:0; color:#124e49 }
  @media (prefers-reduced-motion:no-preference) { .balance span { transition:width .2s } }
  @media(max-width:480px) { button {padding:6px} .cell { font-size:14px } }
</style>
<section aria-label="Explore finite partitions">
  <header><h3>What survives a split?</h3><button id="reset">Reset</button></header>
  <div class="cells" id="cells"></div>
  <div class="actions">
    <button id="split">Split tail</button>
    <button id="undo">Rejoin tail</button>
  </div>
  <p id="identity"></p>
  <div class="labels"><span id="neg"></span><span id="pos"></span></div>
  <div class="balance" aria-hidden="true"><span id="minus"></span><span id="plus"></span></div>
  <div class="numbers"><span>Signed sum <b id="sum"></b></span><span>Cost <b id="cost"></b></span></div>
  <p>Choose weights for the first two points. Can you tell which pair was used from the merged cell alone?</p>
  <div class="actions" role="group" aria-label="Weights at 1 and one half">
    <button data-t="0">1, 1</button>
    <button data-t="1">2, 0</button>
    <button data-t="2">3, −1</button>
  </div>
  <div class="actions" style="margin-top:8px"><button id="merge"></button></div>
  <p role="status" aria-atomic="true" id="feedback"></p>
</section>`;
    const el = id => root.getElementById(id);
    const signed = x => x > 0 ? "+" + x : String(x).replace("-", "−");
    let n = 3, t = 0, merged = false;
    const pairs = root.querySelectorAll("[data-t]");
    function draw(previous = n) {
      const cells = merged ? [["Pair", 2]] : [["1", 1+t], ["1/2", 1-t]];
      for (let i = 3; i <= n; i++) cells.push(["1/" + i, 1]);
      cells.push(["Tail", -n]);
      el("cells").style.setProperty("--count", cells.length);
      el("cells").replaceChildren(...cells.map(([name, weight], i) => {
        const cell = document.createElement("div");
        cell.className = "cell " + (name === "Tail" ? "tail" : i < (merged ? 1 : 2) ? "pair" : "");
        cell.textContent = name;
        const value = document.createElement("strong");
        value.textContent = signed(weight);
        cell.append(value);
        return cell;
      }));
      el("split").disabled = n === 6;
      el("undo").disabled = n === 2;
      const k = previous === n ? (n === 6 ? n-1 : n) : Math.min(n, previous);
      const action = previous > n ? "Rejoined" : previous < n ? "Split" : n === 6 ? "Last split" : "Next split";
      const equation = action + " at 1/" + (k+1) + ".  " + signed(-k) + " = 1 + (" + signed(-k-1) + ").";
      el("identity").textContent = equation;
      const positive = cells.reduce((s,[,w]) => s + Math.max(0,w), 0);
      const negative = cells.reduce((s,[,w]) => s + Math.min(0,w), 0);
      const cost = positive - negative;
      el("neg").textContent = "Negative " + signed(negative);
      el("pos").textContent = "Positive " + signed(positive);
      el("minus").style.width = (-negative * 50 / 7) + "%";
      el("plus").style.width = (positive * 50 / 7) + "%";
      el("sum").textContent = positive + negative;
      el("cost").textContent = cost;
      pairs.forEach(b => b.setAttribute("aria-pressed", Number(b.dataset.t) === t));
      el("merge").textContent = merged ? "Separate the pair" : "Merge the pair";
      const note = merged
        ? "The pair weighs +2 for every choice. " + (t === 2 ? "Merging cancels one positive and one negative unit, hiding two units of cost." : "Try another pair. Does any displayed cell change?")
        : "The first point alone weighs " + signed(1+t) + ". " + (t === 2 ? "Predict the cost after merging +3 and −1." : "The two brown cells together weigh +2.");
      el("feedback").textContent = "Tail " + signed(-n) + ". Total " + (positive+negative) + ". Cost " + cost + ". " + note;
    }
    el("split").onclick = () => { if (n < 6) draw(n++); };
    el("undo").onclick = () => { if (n > 2) draw(n--); };
    el("merge").onclick = () => { merged = !merged; draw(); };
    pairs.forEach(b => b.onclick = () => { t = Number(b.dataset.t); draw(); });
    el("reset").onclick = () => { n = 3; t = 0; merged = false; draw(); };
    draw();
  }
}
customElements.define("cm-partition", CMPartition);
