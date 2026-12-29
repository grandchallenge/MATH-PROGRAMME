// Load MathJax on MkDocs pages with Arithmatex-generated math and on the
// exact Erdős article routes, including articles with zero TeX expressions.
// Accepted-publication parity requires actual startup even for a zero count.
// Documentary pages already include their own pinned MathJax loader.
(() => {
  const erdosArticle = /(?:^|\/)erdos\/problems\/[0-9]{4}\/(?:index\.html)?$/.test(window.location.pathname);
  if (!erdosArticle && !document.querySelector(".arithmatex")) return;
  if (document.querySelector('script[src*="tex-mml-chtml.js"]')) return;

  window.MathJax = {
    tex: {
      // Undefined commands must produce a detectable error, not red literal TeX.
      packages: {"[-]": ["noundefined", "noerrors"]},
      inlineMath: [["\\(", "\\)"]],
      displayMath: [["\\[", "\\]"]],
      processEscapes: true,
      tags: "none"
    },
    options: {
      ignoreHtmlClass: ".*",
      processHtmlClass: "arithmatex"
    }
  };

  const script = document.createElement("script");
  script.src = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js";
  script.defer = true;
  script.crossOrigin = "anonymous";
  script.referrerPolicy = "no-referrer";
  document.head.appendChild(script);
})();
