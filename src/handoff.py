"""Package the prebuilt atlas, reports, calculation data and source."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ("01-directions", "02-angle", "03-force-ratio", "04-magnitudes",
          "05-screening", "06-free-trajectories", "07-ion-drift", "08-local-comparison")


def files():
    yield from (".nojekyll", ".gitignore", "README.md", "environment.yml", "index.html", "pages.css", "pages.js", "atlas.js")
    yield from ("AGENTS.md", "agent.json", "README.en.md", "llms.txt", "llms-full.txt",
                "docs/agent.md", "docs/agent.en.md", "src/reuse.py", "tests/test_science.py")
    for language in ("zh", "en"):
        for theme in ("light", "dark"):
            yield f"docs/reuse/cover-{language}-{theme}.svg"
    for asset in ("index.html", "styles.css", "app.js", "course.js", "entries.js"):
        yield f"guide/{asset}"
    for language in ("en", "zh-en"):
        yield f"report-{language}.html"
        yield f"report-{language}.pdf"
        for chart in CHARTS:
            for extension in ("webp", "gif", "png", "svg"):
                yield f"figures/{language}/{chart}.{extension}"
    for engine in ("matlab", "wolfram"):
        for table in ("forces", "ions", "screening", "trajectory"):
            yield f"data/{engine}_{table}.csv"
    yield from ("data/wolfram_runtime.txt", "data/verification.json", "data/portable-verification.json",
                "data/local_force_comparison.csv", "data/motion_scales.csv",
                "native/matlab-angle.gif", "native/matlab-angle.png", "native/wolfram-angle.svg")
    for name in ("model.m", "model.wl", "animate_electrode.m", "pack_animation.py", "figures.py", "report.py",
                 "report_content.py", "report_html.py", "science.py", "handoff.py"):
        yield f"src/{name}"


def main():
    destination = ROOT/"electrode-lorentz-1t-handoff.zip"
    staging = destination.with_suffix(".tmp")
    sums = []
    try:
        with ZipFile(staging, "w", compression=ZIP_DEFLATED) as archive:
            for name in files():
                content = (ROOT/name).read_bytes()
                archive.writestr(name, content)
                sums.append(f"{sha256(content).hexdigest()}  {name}\n")
            archive.writestr("MANIFEST.sha256", "".join(sums))
        staging.replace(destination)
    finally:
        staging.unlink(missing_ok=True)
    print(f"{destination} | {len(sums)} files + manifest")


if __name__ == "__main__":
    main()
