(function () {
  "use strict";
  const STORAGE_KEY = "robo-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (9)",
    "en": "Built-in Interactive Labs (9)"
  },
  "items": [
    {
      "vi": "Động học & Động lực học",
      "en": "Kinematics & Dynamics",
      "url": "./labs/kinematics-dynamics.html"
    },
    {
      "vi": "Cơ học Newton & Phân tích lực",
      "en": "Newtonian Mechanics",
      "url": "./labs/newtonian-mechanics.html"
    },
    {
      "vi": "Cơ học Lagrange & Phương trình Euler–Lagrange",
      "en": "Lagrangian Mechanics",
      "url": "./labs/lagrangian-mechanics.html"
    },
    {
      "vi": "Cơ học Hamilton & Không gian pha",
      "en": "Hamiltonian Mechanics & Phase Space",
      "url": "./labs/hamiltonian-mechanics.html"
    },
    {
      "vi": "Động lực học Vật rắn & Tensor Quán tính",
      "en": "Rigid Body Mechanics",
      "url": "./labs/rigid-body-mechanics.html"
    },
    {
      "vi": "Động lực học Phi tuyến & Hỗn loạn (Chaos)",
      "en": "Nonlinear Dynamics & Chaos",
      "url": "./labs/nonlinear-dynamics.html"
    },
    {
      "vi": "Cơ học Thiên thể & Quỹ đạo Kepler",
      "en": "Celestial Mechanics & Orbits",
      "url": "./labs/celestial-mechanics.html"
    },
    {
      "vi": "Cơ học Môi trường Liên tục (Ứng suất & Biến dạng)",
      "en": "Continuum Mechanics",
      "url": "./labs/continuum-mechanics.html"
    },
    {
      "vi": "Điều khiển Robot Ballbot (LQR / PID)",
      "en": "Ballbot Control (ROB311)",
      "url": "./labs/ballbot-control-rob311.html"
    }
  ]
},

  {
    "title": {
      "vi": "Nền tảng Robot & Điều khiển",
      "en": "Robotics Foundations"
    },
    "items": [
      {
        "vi": "Interactive Math — Linear Algebra",
        "en": "Interactive Math — Linear Algebra",
        "url": "https://github.com/nglelinh/interactive_math/tree/main/linear-algebra"
      },
      {
        "vi": "Interactive Math — Mechanics",
        "en": "Interactive Math — Mechanics",
        "url": "https://github.com/nglelinh/interactive_math/tree/main/mechanics"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "Visual references for kinematics, Kalman filters, and control." : "T\u00e0i li\u1ec7u tr\u1ef1c quan \u0111\u1ed9ng h\u1ecdc, l\u1ecdc Kalman v\u00e0 \u0111i\u1ec1u khi\u1ec3n robot.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
