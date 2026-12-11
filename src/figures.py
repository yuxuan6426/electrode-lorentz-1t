"""Verify both engines and render publication figures from their checked data."""
import os
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.colors import TwoSlopeNorm
from matplotlib import font_manager
from fontTools.ttLib import TTCollection
import numpy as np
from science import DEBYE, local_comparison

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
FONTS = Path(os.environ.get("ELECTRODE_FONT_DIR", r"C:\Windows\Fonts"))
E = 1.602176634e-19
COLORS = ["#00738a", "#684395", "#aa6100", "#b43547"]
BG, PANEL, INK, GRID = "#ffffff", "#ffffff", "#17212b", "#a6b0b8"


def load(name, engine="matlab"):
    return np.loadtxt(DATA / f"{engine}_{name}.csv", delimiter=",",
                      skiprows=int(name == "forces"), quotechar='"')


def verify():
    data = {}
    for name, absolute in [("forces", 1e-27), ("screening", 1e-25),
                           ("trajectory", 2e-13), ("ions", 1e-16)]:
        a, b = load(name), load(name, "wolfram")
        np.testing.assert_allclose(a, b, rtol=2e-9, atol=absolute, equal_nan=True)
        data[name] = a
    f = data["forces"]
    sheet = f[(f[:, 0] == 1) & (f[:, 1] == 1) & (f[:, 3] == 0)
              & (f[:, 4] == 100) & (f[:, 5] == 1e6)]
    assert len(f) == 4032 and np.all(f[:, 8] == 0)
    np.testing.assert_allclose(sheet[:, 7], E * 100 * np.sin(np.deg2rad(sheet[:, 2])), atol=1e-30)
    assert np.all(f[np.isin(f[:, 2], [0, 180]), 9] == 0)
    np.testing.assert_allclose(sheet[:, 10], E * 1e6)
    signed = f[:, [6, 7, 8, 10]].reshape(2, -1, 4)
    np.testing.assert_allclose(signed[0], -signed[1], atol=0)
    np.testing.assert_allclose(data["trajectory"][:, 3:6].reshape(2, 3, 301, 3)[0, :, :, 1],
                              -data["trajectory"][:, 3:6].reshape(2, 3, 301, 3)[1, :, :, 1])
    summary = {"force_rows": len(f), "trajectory_rows": len(data["trajectory"]),
               "debye_nm": float(data["screening"][20, 1] * 1e9),
               "wolfram": (DATA / "wolfram_runtime.txt").read_text(encoding="utf-8-sig").strip()}
    (DATA / "verification.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return data


def init_fonts():
    temp = ROOT / "data" / ".simsun-render.ttf"
    collection = TTCollection(FONTS / "simsun.ttc")
    try:
        collection.fonts[0].save(temp)
    finally:
        collection.close()
    font_manager.fontManager.addfont(str(temp))
    font_manager.fontManager.addfont(str(FONTS / "times.ttf"))
    plt.rcParams.update({"font.family": ["Times New Roman", "SimSun"], "font.size": 12,
                         "svg.fonttype": "path", "figure.facecolor": BG, "axes.facecolor": PANEL,
                         "axes.edgecolor": GRID, "axes.labelcolor": INK, "text.color": INK,
                         "xtick.color": INK, "ytick.color": INK, "grid.color": GRID,
                         "legend.facecolor": PANEL, "legend.edgecolor": GRID,
                         "axes.unicode_minus": False, "axes.titlepad": 12})
    return temp


def legend(ax, **options):
    ax.legend(framealpha=1, fontsize=10, **options)


def figure(title, subtitle, columns=1):
    fig, axes = plt.subplots(1, columns, figsize=(11, 4.8), squeeze=False)
    fig.subplots_adjust(left=.095, right=.91, bottom=.16, top=.73, wspace=.35)
    fig.text(.095, .91, title, size=23)
    fig.text(.095, .835, subtitle, color="#485966", size=12)
    return fig, axes[0]


def directions(t, data):
    fig, axes = figure(t("Direction at normal incidence", "法向入射的力方向  /  Force directions"),
                       t("B = 1 T  |  φ = 0°  |  v along +z and E along +z  |  normalized arrows",
                         "B = 1 T  |  φ = 0°  |  v 与 E 沿 +z  |  箭头归一化"), 3)
    fig.subplots_adjust(left=.055, right=.945, wspace=.17, bottom=.22, top=.755)
    projection = np.array([[1, -.49, 0], [.13, .24, 1]])
    pad = np.array([[-.88, -.66, 0], [.88, -.66, 0], [.88, .66, 0], [-.88, .66, 0]])
    for ax, angle in zip(axes, (0, 45, 90)):
        ax.set(xlim=(-1.32, 1.32), ylim=(-.67, 1.22), aspect="equal")
        ax.axis("off")
        poly = pad @ projection.T
        ax.fill(poly[:, 0], poly[:, 1], facecolor="#eef2f5", edgecolor="#718596")
        ax.set_title(t(f"α = {angle}°", {0:"法向磁场  /  α = 0°",45:"斜向磁场  /  α = 45°",
                                      90:"切向磁场  /  α = 90°"}[angle]), fontsize=14)
        start = np.array([0., .46])
        ax.plot(*start, "o", color=INK, markersize=5, zorder=5)
        magnetic = data[(data[:, 0] == 1) & (data[:, 1] == 1) & (data[:, 2] == angle)
                        & (data[:, 3] == 0) & (data[:, 4] == 100) & (data[:, 5] == 1e6)][0, 6:9]
        endpoints = [([0, 0, .58], COLORS[0], "v", -.25),
                     (np.array([np.sin(np.deg2rad(angle)), 0, np.cos(np.deg2rad(angle))])*.58, COLORS[1], "B", 0),
                     ([0, 0, .48], COLORS[2], "+Fᴇ", .25), ([0, 0, -.49], COLORS[2], "−Fᴇ", .25)]
        if angle:
            for sign, label in [(1, "+Fʙ"), (-1, "−Fʙ")]:
                endpoints.append((sign * magnetic / np.linalg.norm(magnetic) * .85, COLORS[3], label, 0))
        else:
            ax.text(-.97, .20, "Fʙ = 0", color=COLORS[3], fontsize=12)
        for vector, color, symbol, offset in endpoints:
            origin = start + [offset, 0]
            end = origin + projection @ vector
            ax.annotate("", xy=end, xytext=origin,
                        arrowprops={"arrowstyle": "-|>", "color": color, "lw": 2, "mutation_scale": 13})
            shift = .07 if end[0] >= origin[0] else -.07
            ax.text(end[0]+shift, end[1]+.03, symbol, color=color, size=12,
                    ha="left" if shift > 0 else "right")
        ax.text(.66, -.22, t("electrode", "电极"), color="#344854", ha="center")
        ax.text(-.99, -.47, "z ↑   x ↗   y ↖", color="#344854")
    fig.text(.095, .065, t("+ and − label the charge sign. Electron and anion share the negative branch.",
                           "+、− 表示粒子电荷符号。电子与一价阴离子同属负电荷分支。"), size=11)
    return fig


def angular(t):
    fig, (ax, bx) = figure(t("Magnetic force across orientation", "磁力随磁场方向变化  /  Angular dependence"),
                          t("B = 1 T  |  θ is the angle between v and B", "B = 1 T  |  θ 为速度与磁场的夹角"), 2)
    angle = np.linspace(0, 180, 361)
    amp = np.sin(np.deg2rad(angle))
    ax.plot(angle, amp, color=COLORS[0], lw=2.6)
    ax.fill_between(angle, amp, color=COLORS[0], alpha=.15)
    ax.set(xlabel="θ (°)", ylabel="Fʙ / (|q|vB)", xticks=np.arange(0, 181, 30), ylim=(0, 1.08))
    for speed, color in zip([1e-3, 1, 100, 1e6], COLORS):
        bx.plot(angle[1:-1], (E*speed*amp)[1:-1], color=color, lw=2, label=f"{speed:.0e} m/s")
    bx.set(xlabel="θ (°)", ylabel="Fʙ (N)", yscale="log", xticks=np.arange(0, 181, 30))
    legend(bx, ncol=2, loc="lower center")
    for item in (ax, bx): item.grid(alpha=.45)
    return fig


def force_map(t):
    fig, (ax,) = figure(t("Where magnetic and electric forces compete", "磁力与电场力的相对大小  /  Force ratio"),
                        t("B = 1 T  |  θ = 90°  |  magnetic/electric force ratio = vB/|E|",
                          "B = 1 T  |  θ = 90°  |  磁力与电场力之比 = vB/|E|"))
    x, y = np.meshgrid(np.linspace(-3, 8, 301), np.linspace(0, 8, 241))
    image = ax.imshow(x-y, extent=(-3, 8, 0, 8), origin="lower", aspect="auto",
                      cmap="PuOr_r", norm=TwoSlopeNorm(vmin=-11, vcenter=0, vmax=8))
    ax.plot([0, 8], [0, 8], color=INK, linestyle="--", linewidth=1.8)
    ax.text(3.25, 3.78, t("equal magnitudes", "两力等大"), color=INK, rotation=33,
            bbox={"facecolor": BG, "pad": 3, "edgecolor":"none"})
    ax.set(xlabel=t("log₁₀ speed (m/s)", "速度 log₁₀(v / (m/s))"),
           ylabel=t("log₁₀ electric field (V/m)", "电场 log₁₀(|E| / (V/m))"))
    cb = fig.colorbar(image, ax=ax, pad=.025)
    cb.set_label("log₁₀(Fʙ / Fᴇ)")
    return fig


def magnitudes(t, ions):
    fig, (ax,) = figure(t("Absolute forces at 1 T", "磁力与静电力的数量级  /  Absolute forces"),
                        t("θ = 90° for magnetic cases  |  thermal speed uses one component",
                          "磁力取 θ = 90°  |  离子热速度采用单分量均方根"))
    electron = (2*E/9.1093837139e-31)**.5
    values = E*np.array([.001, ions[0, 3], ions[1, 3], electron, 1e5, 1e6, 1e7, 1e8])
    names = [t("Selected drift 10⁻³ m/s","漂移示例 10⁻³ m/s"), t("Na⁺ thermal","Na⁺ 热运动"),
             t("Cl⁻ thermal","Cl⁻ 热运动"),t("Free electron 1 eV","自由电子 1 eV"),
             "E = 0.1 MV/m", "E = 1 MV/m", "E = 10 MV/m", "E = 100 MV/m"]
    ys = np.arange(len(names))
    colors = [COLORS[0]]*4 + [COLORS[2]]*4
    ax.hlines(ys, 1e-23, values, colors=colors, alpha=.68, lw=2)
    ax.scatter(values, ys, color=colors, s=32, zorder=3)
    fig.subplots_adjust(left=.24)
    ax.set(xscale="log", xlim=(1e-23, 6e-11), xlabel="Force / N" if t("en","zh")=="en" else "力 / N",
           yticks=ys, yticklabels=names, ylim=(7.6,-.6))
    ax.grid(axis="x", alpha=.45)

    return fig


def screening(t, screen):
    fig, (ax, bx) = figure(t("Electric double layer and a nearby ion", "双电层与邻近离子的静电力  /  Screening"),
                          t("Water  |  25 °C  |  0.10 mol/L NaCl  |  ideal Debye screening",
                            "水溶液  |  25 °C  |  0.10 mol/L NaCl  |  理想德拜屏蔽"), 2)
    z_nm, force, separation, pair = screen[:,1]*1e9, screen[:,3], screen[:,4]*1e9, screen[:,5]
    ax.semilogy(z_nm, force, color=COLORS[0], lw=2.5)
    ax.axvline(z_nm[20], color=COLORS[2], lw=1.4, ls="--", label=f"λD = {z_nm[20]:.3f} nm")
    ax.set(title=t("Mean field, ψd = +5 mV","平均场，ψd = +5 mV"), xlabel=t("Distance z from diffuse-plane (nm)","距扩散层起点 z (nm)"), ylabel="|Fᴇ| (N)")
    legend(ax)
    bx.semilogy(separation, pair, color=COLORS[3], lw=2.5)
    bx.set(title=t("Screened pair force","离子对屏蔽力"), xlabel=t("Ion separation r (nm)","离子间距 r (nm)"), ylabel="|Fpair| (N)")
    inset = bx.inset_axes([.39, .59, .58, .38])
    inset.set(xlim=(-.9, 3.05), ylim=(-.4, 1.4))
    inset.axis("off")
    for yy, right_symbol, label in [(1, "+", t("repel", "相斥")), (0, "−", t("attract", "相吸"))]:
        inset.scatter([0, 1], [yy, yy], s=100, color=[COLORS[2],COLORS[2] if yy else COLORS[0]], zorder=3)
        for xx, symbol in ((0, "+"), (1, right_symbol)):
            inset.text(xx, yy, symbol, ha="center", va="center", fontsize=10, color=BG, zorder=4)
            direction = (2*xx-1)*(2*yy-1)
            inset.annotate("", (xx+.54*direction, yy), (xx+.18*direction, yy),
                           arrowprops={"arrowstyle":"->","color":COLORS[3],"lw":1.4})
        inset.text(1.81, yy, label, fontsize=10, va="center")
    for item in (ax,bx): item.grid(alpha=.45)
    return fig


def trajectory(t, trajectory_data):
    fig, _ = figure(t("Ideal motion in uniform magnetic field", "均匀磁场中的理想轨迹  /  Free particle"),
                    t("E = 0, collisionless  |  one cyclotron period  |  coordinates in v₀/ωc",
                      "E = 0、无碰撞  |  一个回旋周期  |  坐标单位为 v₀/ωc"))
    fig.axes[0].remove()
    fig.subplots_adjust(left=.08, right=.93, bottom=.12, top=.74, wspace=.2)
    for i, angle in enumerate([0,45,90],1):
        ax = fig.add_subplot(1,3,i,projection="3d", facecolor=BG)
        for sign, color, name in [(-1,COLORS[3],"−e"),(1,COLORS[0],"+e")]:
            trace = trajectory_data[(trajectory_data[:,0]==sign)&(trajectory_data[:,1]==angle),3:6]
            ax.plot(*trace.T, color=color,lw=2, label=name)
        ax.view_init(elev=20, azim=-51)
        ax.set(xlabel="x",ylabel="y",zlabel="z", title=f"α = {angle}°")
        ax.tick_params(labelsize=8)
        for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
            axis.set_pane_color((1,1,1,1))
        if i == 3: legend(ax, loc="upper right")
    return fig


def hall(t, ions):
    fig, (ax, bx) = figure(t("Average drift in water", "水溶液中的平均漂移  /  Ion deflection"),
                          t("E along +z, B along +x  |  low-field linear mobility  |  B = 1 T",
                            "E 沿 +z，B 沿 +x  |  低场线性迁移率近似  |  B = 1 T"), 2)
    for row, label, color in zip(ions, ("Na⁺", "Cl⁻"), COLORS):
        sign, _, mu, _, _ = row
        z = sign*np.linspace(0, 1, 50)
        ax.plot(z, sign*z*mu*1e8, color=color,lw=2.5,label=label)
        ax.scatter([z[-1]],[mu*1e8],color=color)
    ax.set(xlabel="z / |Δz|max", ylabel="10⁸ y / |Δz|max", title=t("Magnified transverse drift","放大的横向漂移"))
    ax.axvline(0,color=GRID)
    ax.axhline(0,color=GRID)
    legend(ax)
    bx.bar(["Na⁺","Cl⁻"], ions[:,2]*1e8, color=COLORS[:2], width=.48)
    bx.set(ylabel="10⁸ tan δ", title=t("Deflection from electric drift","相对电场漂移的偏转"),ylim=(0,9.5))
    for item in (ax,bx): item.grid(alpha=.35)
    return fig


def local_forces(t):
    fig, (direction, size) = figure(
        t("Three forces at one position", "同一位置的三种受力"),
        t("B = 1 T  |  aqueous 0.10 mol/L NaCl at 25 °C  |  z = r = λD = %.3f nm" % (DEBYE*1e9),
          "B = 1 T  |  25 °C、0.10 mol/L NaCl 水溶液  |  z = r = λD = %.3f nm" % (DEBYE*1e9)), 2)
    fig.subplots_adjust(left=.085, right=.95, bottom=.245, top=.72, wspace=.48)
    rows = {(row[0], row[4]): row for row in local_comparison() if row[2] == 1}
    colors = (COLORS[0], COLORS[2], COLORS[3])
    species = ("electron_1eV", "Na_plus", "Cl_minus")

    direction.set(xlim=(-1.28, 1.37), ylim=(-.44, 1.18), aspect="equal", xticks=[], yticks=[])
    for spine in direction.spines.values():
        spine.set_visible(False)
    direction.set_title(t("Direction for Na⁺", "Na⁺ 的受力方向"))
    direction.axhline(0, color=GRID, lw=1)
    direction.axvline(0, color=GRID, lw=1)
    direction.text(1.27, -.10, "+y", ha="right")
    direction.text(.08, 1.02, "+z")
    direction.scatter([0, 1.12], [0, 0], color=INK, s=16, zorder=4)
    direction.text(1.07, -.23, t("+e neighbor", "+e 邻离子"), ha="center", fontsize=10)
    arrows = []
    for (dx, dz), color, label, label_xy in zip(
        [(1, 0), (0, 1), (-1, 0)], colors,
        [t("Magnetic", "磁力"), t("Mean electric", "平均静电力"), t("Ion pair", "邻离子力")],
        [(.53, .10), (.08, .72), (-1.15, .10)]
    ):
        arrow = direction.annotate("", (dx, dz), (0, 0),
                                   arrowprops={"arrowstyle": "-|>", "lw": 2, "color": color})
        label_artist = direction.text(*label_xy, label, color=color, fontsize=10)
        arrows.append((arrow, label_artist))

    size.set(xscale="log", xlim=(1e-18, 8e-12), ylim=(-.47, 2.47),
             yticks=[2, 1, 0], yticklabels=[t("1 eV electron", "1 eV 自由电子"), "Na⁺", "Cl⁻"],
             xlabel=t("Force magnitude (N)", "力的大小（N）"))
    size.set_title(t("Magnitudes on a shared scale", "同一标度下的力值"))
    size.grid(axis="x", alpha=.5)
    magnetic, = size.plot([], [], 'o', color=colors[0], label=t("Magnetic", "磁力"))
    for color, column, marker, label in [(colors[1], 10, "s", t("Mean electric", "平均静电力")),
                                         (colors[2], 11, "D", t("Ion pair", "邻离子力"))]:
        size.plot([abs(rows[name, 90][column]) for name in species], [2, 1, 0], marker,
                  color=color, ls='none', label=label)
    legend(size, loc="upper center", bbox_to_anchor=(.5, -.30), ncol=3, frameon=False)
    state = fig.text(.095, .080, "", size=10, color=INK)

    def update(angle):
        magnetic.set_data([abs(rows[name, angle][9]) or np.nan for name in species], [2, 1, 0])
        for artist in arrows[0]:
            artist.set_visible(angle not in (0, 180))
        state.set_text(t("α = %3d°  |  arrows show direction  |  v along +z, B in xz" % angle,
                         "α = %3d°  |  箭头表示方向  |  v 沿 +z，B 位于 xz 平面" % angle))

    update(90)
    return fig, update


def main():
    data = verify()
    temp = init_fonts()
    try:
        for lang in ("en", "zh-en"):
            directory = FIGURES / lang
            directory.mkdir(parents=True, exist_ok=True)
            def translate(en, zh):
                return en if lang == "en" else zh
            figures = [
                ("01-directions", directions(translate,data["forces"])),
                ("02-angle", angular(translate)),
                ("03-force-ratio", force_map(translate)),
                ("04-magnitudes", magnitudes(translate,data["ions"])),
                ("05-screening", screening(translate,data["screening"])),
                ("06-free-trajectories", trajectory(translate,data["trajectory"])),
                ("07-ion-drift", hall(translate,data["ions"])),
            ]
            for name, fig in figures:
                for extension in ("png","svg"):
                    fig.savefig(directory / f"{name}.{extension}", dpi=230)
                plt.close(fig)
            fig, update = local_forces(translate)
            for extension in ("png","svg"):
                fig.savefig(directory / f"08-local-comparison.{extension}", dpi=230)
            animation = FuncAnimation(fig, update, frames=range(0, 181, 5), cache_frame_data=False)
            animation.save(directory / "08-local-comparison.gif", writer=PillowWriter(fps=8), dpi=144)
            plt.close(fig)
    finally:
        temp.unlink()


if __name__ == "__main__":
    main()
