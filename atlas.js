const strings = {
  title: [
    "1 T 可调磁场下电极–溶液界面荷电粒子的洛伦兹力与静电力对比研究",
    "Lorentz vs. Electrostatic Forces Near an Electrode–Electrolyte Interface in a 1 T Field",
  ],
  cation: ["一价阳离子 (+e)", "Monovalent cation (+e)"],
  negative: ["电子或一价阴离子 (−e)", "Electron or monovalent anion (−e)"],
  out: ["+z，朝向溶液", "+z, into solution"],
  in: ["−z，朝向电极", "−z, toward electrode"],
  plot: ["磁力在电极面的投影与法向电场力", "Magnetic force in the surface plane and normal electric force"],
  localCsv: ["局部受力 CSV", "Local comparison CSV"],
  scalesCsv: ["回旋尺度 CSV", "Motion scales CSV"],
  notes: ["README.md", "README.md"],
  settings: ["阅读设置", "Reading settings"],
  theme: ["切换明暗阅读模式", "Toggle light or dark mode"],
  navigation: ["主导航", "Main navigation"],
  sidebar: ["报告导览", "Report navigation"],
  toc: ["报告目录", "Report contents"],
};

const searchIndex = [
  { href: "#sec-1-model", zh: "1. 研究问题、物理模型与核心结论速览", en: "1. Research Problem, Physical Model, and Key Findings", kw: "模型 结论 Debye 坐标 model summary" },
  { href: "#table-1", zh: "表 1  核心研究问题定量结论总览", en: "Table 1. Summary of Quantitative Findings", kw: "表1 table summary findings" },
  { href: "#sec-2-lorentz", zh: "2. 1 T 可调方向磁场下的洛伦兹力", en: "2. Lorentz Force in a 1 T Tunable Field", kw: "洛伦兹力 方向 大小 夹角 Lorentz orientation angle" },
  { href: "#01-directions", zh: "图 1  法向入射三维受力方向几何", en: "Fig. 1. 3D Force Geometry at Normal Incidence", kw: "01-directions 图1 方向 几何 geometry" },
  { href: "#table-2", zh: "表 2  磁场取向对初始磁力与轨迹的影响", en: "Table 2. Field Orientation and Initial Lorentz Force", kw: "表2 table orientation normal oblique tangential" },
  { href: "#02-angle", zh: "图 2  1 T 磁力随夹角 θ 与速度标度", en: "Fig. 2. Angular & Speed Scaling of 1 T Lorentz Force", kw: "02-angle 图2 夹角 sin speed" },
  { href: "#calculator", zh: "2.3 交互式 1 T 任意方向受力计算器", en: "2.3 Interactive 1 T Force Calculator", kw: "计算器 calculator interactive angle alpha phi" },
  { href: "#sec-3-motion", zh: "3. 洛伦兹力如何改变电子与离子的运动方向", en: "3. How the Lorentz Force Alters Particle Trajectories", kw: "运动方向 轨迹 回旋 螺旋 漂移 motion trajectory cyclotron drift" },
  { href: "#06-free-trajectories", zh: "图 3  无碰撞自由粒子直线/螺旋/圆周轨迹", en: "Fig. 3. Collisionless Line, Helix, and Cyclotron Circle", kw: "06-free-trajectories 图3 轨迹 螺旋 回旋 helix circle" },
  { href: "#table-3", zh: "表 3  三类粒子回旋尺度与水溶液漂移偏角", en: "Table 3. Gyration Scales and Aqueous Drift Tilt", kw: "表3 table gyroradius gyroperiod Na+ Cl- electron" },
  { href: "#07-ion-drift", zh: "图 4  25 °C 水溶液中 Na⁺ 与 Cl⁻ 霍尔漂移", en: "Fig. 4. Aqueous Steady-State Hall Drift of Na⁺ & Cl⁻", kw: "07-ion-drift 图4 水溶液 漂移 霍尔 Hall drift mobility" },
  { href: "#sec-4-comparison", zh: "4. 与界面静电力（电极与周围离子）对比", en: "4. Comparison with Interfacial Electrostatic Forces", kw: "静电力 电极 双电层 周围离子 屏蔽 electrostatic double layer screening" },
  { href: "#03-force-ratio", zh: "图 5  磁力与局部静电力竞争相图", en: "Fig. 5. Magnetic vs. Electrostatic Regime Map", kw: "03-force-ratio 图5 比值 相图 ratio regime" },
  { href: "#04-magnitudes", zh: "图 6  跨 14 个数量级的代表力值分布", en: "Fig. 6. Representative Forces Across 14 Decades", kw: "04-magnitudes 图6 数量级 magnitudes" },
  { href: "#table-4", zh: "表 4  代表性粒子磁力与静电场力大小对照", en: "Table 4. Representative Force Magnitudes", kw: "表4 table magnitude 1 MV/m" },
  { href: "#05-screening", zh: "图 7  双电层平均场与邻近离子屏蔽库仑力", en: "Fig. 7. Double-Layer Mean Field & Screened Pair Force", kw: "05-screening 图7 双电层 屏蔽 邻离子 Debye Coulomb" },
  { href: "#08-local-comparison", zh: "图 8  同一位置 z = r = λ_D 三力终极对照", en: "Fig. 8. Same-Point Comparison at z = r = λ_D", kw: "08-local-comparison 图8 同点 三力 局部 local comparison" },
  { href: "#table-5", zh: "表 5  z = r = λ_D 同点三力定量对照表", en: "Table 5. Same-Point Force Comparison at z = r = λ_D", kw: "表5 table local comparison Na+ Cl- electron" },
  { href: "#sec-5-conclusions", zh: "5. 主要研究结论、模型边界与数值复核", en: "5. Conclusions, Model Boundaries, and Verification", kw: "结论 边界 MHD MATLAB Wolfram Python verification" },
  { href: "#references", zh: "参考文献", en: "References", kw: "参考 文献 OpenStax Israelachvili Bard Faulkner aqion" },
];

const byId = id => document.getElementById(id);
const controls = ["charge", "incidence", "speed", "electric", "polar", "azimuth"].map(byId);
const resultIds = ["mag-result", "elec-result", "ratio-result", "tilt-result", "vector-result"];
// Set exact cardinal components to zero without erasing small, nonzero angles.
const sine = degrees => degrees % 180 === 0 ? 0 : Math.sin(degrees * Math.PI / 180);
const cosine = degrees => degrees % 180 === 90 ? 0 : Math.cos(degrees * Math.PI / 180);
const display = number => (number === 0 ? "0" : number.toExponential(4));

function readForces() {
  const [charge, incidence, speed, electric, polar, azimuth] = controls.map(input => Number(input.value));
  if (controls.some(input => !input.validity.valid || input.value === "")) {
    resultIds.forEach(id => { byId(id).textContent = "—"; });
    ["magnetic-arrow", "electric-arrow", "field-plane-arrow", "field-normal-arrow"].forEach(id => {
      byId(id).style.display = "none";
    });
    return;
  }
  const az = azimuth * Math.PI / 180;
  const coefficient = 1.602176634e-19 * charge * incidence * speed * sine(polar);
  const fx = -coefficient * sine(azimuth);
  const fy = coefficient * cosine(azimuth);
  const mag = Math.hypot(fx, fy);
  const fieldInPlane = 39 * Math.sin(polar * Math.PI / 180);
  const fieldZ = 39 * Math.cos(polar * Math.PI / 180);
  const inPlaneArrow = byId("field-plane-arrow");
  inPlaneArrow.style.display = Math.abs(fieldInPlane) > 1e-12 ? "" : "none";
  inPlaneArrow.setAttribute("x2", 108 + fieldInPlane * Math.cos(az));
  inPlaneArrow.setAttribute("y2", 73 - fieldInPlane * Math.sin(az));
  const normalArrow = byId("field-normal-arrow");
  normalArrow.style.display = Math.abs(fieldZ) > 1e-12 ? "" : "none";
  normalArrow.setAttribute("y2", 73 - fieldZ);
  const fe = charge * 1.602176634e-19 * electric;
  byId("mag-result").textContent = display(mag);
  byId("elec-result").textContent = display(fe);
  byId("ratio-result").textContent = fe ? display(mag / Math.abs(fe)) : mag ? "∞" : "—";
  byId("tilt-result").textContent = (fe || mag) ? (180 / Math.PI * Math.atan2(mag, Math.abs(fe))).toPrecision(5) : "—";
  byId("vector-result").textContent = "(" + [fx, fy, 0].map(display).join(", ") + ")";
  const magneticArrow = byId("magnetic-arrow");
  magneticArrow.style.display = mag ? "" : "none";
  magneticArrow.setAttribute("x2", mag ? 108 + 51 * fx / mag : 108);
  magneticArrow.setAttribute("y2", mag ? 73 - 51 * fy / mag : 73);
  const electricArrow = byId("electric-arrow");
  electricArrow.style.display = fe ? "" : "none";
  electricArrow.setAttribute("y2", 73 - Math.sign(fe) * 51);
}

function selectLanguage(language) {
  const en = language === "en";
  const localeIndex = Number(en);
  const dir = en ? "en" : "zh-en";
  document.documentElement.lang = language;
  document.title = strings.title[localeIndex];

  document.querySelectorAll("[data-language]").forEach(button => {
    button.setAttribute("aria-pressed", String(language === button.dataset.language));
  });
  document.querySelectorAll("[data-lang]").forEach(node => {
    node.hidden = node.dataset.lang !== language;
  });
  document.querySelectorAll("[data-text]").forEach(node => {
    const entry = strings[node.dataset.text];
    if (entry) node.textContent = entry[localeIndex];
  });
  document.querySelectorAll("[data-label]").forEach(node => {
    const entry = strings[node.dataset.label];
    if (entry) node.setAttribute("aria-label", entry[localeIndex]);
  });
  document.querySelectorAll("[data-en-href]").forEach(link => {
    link.href = en ? link.dataset.enHref : link.dataset.localHref;
  });

  const notes = document.querySelector('a[data-text="notes"]');
  if (notes) {
    const file = en ? "README.en.md" : "README.md";
    notes.href = location.protocol === "file:" ? file :
      "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/" + file;
    notes.textContent = file;
  }
  const tocBtn = document.querySelector("[data-toc-toggle]");
  if (tocBtn) {
    tocBtn.dataset.close = en ? "Collapse" : "收起";
    tocBtn.dataset.open = en ? "Expand" : "展开";
    const expanded = tocBtn.getAttribute("aria-expanded") !== "false";
    tocBtn.textContent = expanded ? tocBtn.dataset.close : tocBtn.dataset.open;
  }

  document.querySelectorAll("figure[data-fig]").forEach(figure => {
    const key = figure.dataset.fig;
    const prefix = "figures/" + dir + "/" + key;
    const source = figure.querySelector("picture source");
    const img = figure.querySelector("img");
    if (source) source.srcset = prefix + ".png";
    if (img) {
      img.src = prefix + ".webp";
      img.alt = en ? img.dataset.altEn : img.dataset.altZh;
    }
    figure.querySelectorAll("a[data-fig-ext]").forEach(link => {
      link.href = prefix + "." + link.dataset.figExt;
    });
  });

  byId("search-query").placeholder = en
    ? "Search sections, figures, tables, or data…"
    : "检索章节、图表、报告或数据…";
  updateSearch();
}

function updateSearch() {
  const input = byId("search-query");
  const results = byId("search-results");
  const status = byId("search-status");
  const terms = input.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  const en = document.documentElement.lang === "en";

  const resources = Array.from(document.querySelectorAll("[data-search]"), link => ({
    href: link.getAttribute("href"),
    label: link.textContent,
    keywords: link.getAttribute("href") + " " + link.textContent,
  }));
  const reportEntries = searchIndex.map(item => ({
    href: item.href,
    label: en ? item.en : item.zh,
    keywords: item.zh + " " + item.en + " " + item.kw,
  }));

  const matches = terms.length
    ? [...reportEntries, ...resources].filter(({ label, keywords = "" }) =>
        terms.every(term => (label + " " + keywords).toLocaleLowerCase().includes(term))
      )
    : [];

  const entries = matches.map(({ href, label }) => {
    const entry = document.createElement("li");
    const link = document.createElement("a");
    link.href = href;
    link.textContent = label;
    entry.append(link);
    return entry;
  });
  results.replaceChildren(...entries);
  results.hidden = entries.length === 0;
  status.textContent = !terms.length
    ? ""
    : en
      ? matches.length + " results"
      : "找到 " + matches.length + " 项";
}

function handleForceEdit() {
  const url = new URL(location.href);
  if (url.searchParams.get("preset") === "normal" && location.protocol !== "file:") {
    for (const key of ["preset", "q", "alpha", "phi", "ez"]) url.searchParams.delete(key);
    history.replaceState(null, "", url);
  }
  readForces();
}
controls.forEach(control => control.addEventListener("input", handleForceEdit));
document.querySelectorAll("[data-language]").forEach(button =>
  button.addEventListener("click", () => {
    selectLanguage(button.dataset.language);
    const url = new URL(location.href);
    if (button.dataset.language === "en") url.searchParams.set("lang", "en");
    else url.searchParams.delete("lang");
    if (location.protocol !== "file:") history.replaceState(null, "", url);
  })
);
byId("atlas-search").addEventListener("submit", event => {
  event.preventDefault();
  updateSearch();
});
byId("search-query").addEventListener("input", updateSearch);
// A guide link carries one complete normal-incidence case. Ignore partial or
// ambiguous input so a mismatched pair of fields never looks like a result.
function readGuideCase(query) {
  if (query.getAll("preset").length !== 1 || query.get("preset") !== "normal") return;
  const keys = ["q", "alpha", "phi", "ez"];
  if (keys.some(key => query.getAll(key).length !== 1)) return;
  const [q, alpha, phi, ez] = keys.map(key => query.get(key));
  if (!["1", "-1"].includes(q) || !/^(0|[1-9][0-9]{0,2})$/.test(alpha) || Number(alpha) > 180 ||
      !["0", "90", "180", "270"].includes(phi) ||
      !["0", "100000", "1000000", "-1000000"].includes(ez)) return;
  const values = [q, "1", "100", ez, alpha, phi];
  controls.forEach((control, i) => { control.value = values[i]; });
}

const initialQuery = new URLSearchParams(location.search);
readGuideCase(initialQuery);
selectLanguage(initialQuery.get("lang") === "en" ? "en" : "zh-CN");
readForces();
