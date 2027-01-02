// A lift x of the nonzero class defines a section exactly when 2x = 0.
class CMSectionTest extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({mode:"open"});
    root.innerHTML = `
<style>
  :host { display:block; margin:1rem 0; color:#17353c; font:16px/1.45 system-ui,sans-serif }
  * { box-sizing:border-box }
  section { background:#fbfbf8; border:1px solid #aec5c1; border-radius:12px; padding:clamp(10px,3%,24px) }
  .row { display:flex; flex-wrap:wrap; align-items:center; gap:6px; justify-content:space-between }
  button { min-height:44px; padding:7px 10px; border:1px solid #699b92; border-radius:6px; background:white; color:#005951; font:600 1em system-ui; cursor:pointer }
  button:enabled:hover { background:#d5eeea; color:#14383b }
  #step, button[aria-pressed=true] { background:#00695f; color:white; flex:auto }
  .groups button { flex:1 }
  button:disabled { color:#566565; background:#edf0ed; border-color:#ccd6d2; cursor:default }
  button:focus-visible { outline:3px solid #a25300; outline-offset:2px }
  .choose { margin:14px 0 }
  .choose button { width:44px; font-size:1.15em }
  #k { min-width:58px; text-align:center }
  .path { display:grid; grid-template-columns:1fr 22px 1fr 22px 1fr; align-items:center; text-align:center; margin:5px 0 14px }
  .path span { padding:11px 0; font:600 1.13em Georgia,serif; background:#17353c; color:white; border-radius:6px }
  #below span { background:#d5eeea; color:#00584f }
  .path span.pending, #below span.pending { background:transparent; color:#526768; border:1px dashed #748b89 }
  .path i { font-style:normal }
  .label { font-weight:600; font-size:.92em }
  #result { margin:12px 0 0; border-top:1px solid #aec5c1; padding-top:10px }
  @media(max-width:440px) { button { padding:6px } .path span { font-size:1em } }
</style>
<section aria-label="Test a section">
  <div class="row groups" role="group" aria-label="Middle group">
    <button id="integers">Integers</button><button id="direct">Direct sum</button>
  </div>
  <div class="row choose">
    <div class="row"><button id="less" aria-label="Decrease k">−</button><b id="k"></b><button id="more" aria-label="Increase k">+</button></div>
    <button id="reset">Reset</button>
  </div>
  <div class="label" id="lift"></div>
  <div class="path" id="above"></div>
  <div class="label">Quotient · add 1 modulo 2</div>
  <div class="path" id="below"></div>
  <div class="row"><button id="step"></button></div>
  <p id="result" role="status" aria-atomic="true"></p>
</section>`;
    const el = id => root.getElementById(id);
    const number = n => String(n).replace("-", "−");
    let direct = false, k = 1, step = 0;
    function path(id, values) {
      const row = el(id);
      row.replaceChildren();
      values.forEach((value, j) => {
        if (j) {
          const arrow = document.createElement("i");
          arrow.textContent = "→";
          row.append(arrow);
        }
        const box = document.createElement("span");
        if (j > step) box.className = "pending";
        box.textContent = j > step ? "?" : value;
        row.append(box);
      });
    }
    function draw() {
      const parity = ["0̅", "1̅", "0̅"];
      const x = direct ? k : 2*k + 1;
      const points = parity.map((r,j) => direct ? "(" + number(j*x) + ", " + r + ")" : number(j*x));
      const d = direct ? 2*x : x;
      el("integers").setAttribute("aria-pressed", !direct);
      el("direct").setAttribute("aria-pressed", direct);
      el("less").disabled = k === -4;
      el("more").disabled = k === 4;
      el("k").textContent = "k = " + number(k);
      el("lift").textContent = (direct ? "x = (k, 1̅) = " : "x = 2k + 1 = ") + points[1];
      path("above", points);
      path("below", parity);
      el("step").textContent = ["Add the lift", "Add it again", "Trace again"][step];
      const verdict = d === 0 ? "Both paths close. This lift gives a section." :
        "Only the quotient returns to zero. This lift fails.";
      el("result").textContent = [
        "The lift is " + points[1] + ". Predict where two steps will take you.",
        "The lift " + points[1] + " projects to 1 modulo 2. Will the next step take both rows back to zero?",
        verdict + " The upper path ends at " + points[2] + ". Its kernel coordinate is " + number(d) +
          (direct ? " (the first entry)." : " (half the endpoint).")
      ][step];
    }
    function start(group, value) {
      direct = group;
      k = value;
      step = 0;
      draw();
    }
    el("integers").onclick = () => start(false, k);
    el("direct").onclick = () => start(true, k);
    el("less").onclick = () => start(direct, k-1);
    el("more").onclick = () => start(direct, k+1);
    el("reset").onclick = () => start(false, 1);
    el("step").onclick = () => { step = (step+1)%3; draw(); };
    draw();
  }
}
customElements.define("cm-section-test", CMSectionTest);
