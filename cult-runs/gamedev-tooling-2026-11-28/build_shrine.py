"""Regenerate shrine.html: a status board of the run's research files."""
import html
import pathlib
import re
import time

ROOT = pathlib.Path(__file__).parent
FILES = [
    ("Acolyte Engine Bridges", "findings/engine-bridges.md"),
    ("Acolyte Build and QA", "findings/build-qa.md"),
    ("Acolyte Content Tools", "findings/content-tools.md"),
    ("Acolyte Animation", "findings/animation.md"),
    ("Acolyte 3D Generation", "findings/3d-generation.md"),
    ("Acolyte Asset Pipeline", "findings/asset-pipeline.md"),
    ("Acolyte Critic", "review/critique.md"),
    ("Acolyte Integrator", "integration/proposal.md"),
]


def summary(path: pathlib.Path) -> tuple[str, int, list[str]]:
    if not path.exists():
        return ("not started", 0, [])
    text = path.read_text(errors="replace")
    heads = [h.strip("# ").strip() for h in re.findall(r"^#{2,3} .+$", text, re.M)][:12]
    return ("in progress", len(text.encode()), heads)


rows = []
for name, rel in FILES:
    state, size, heads = summary(ROOT / rel)
    items = "".join(f"<li>{html.escape(h)}</li>" for h in heads)
    rows.append(
        f"<tr><td>{html.escape(name)}</td><td><code>{rel}</code></td><td>{state}</td>"
        f"<td>{size // 1024} KiB</td><td><ul>{items}</ul></td></tr>"
    )

verdicts = ""
crit = ROOT / "review/critique.md"
if crit.exists():
    text = crit.read_text(errors="replace")
    counts = {v: len(re.findall(rf"\b{v}\b", text)) for v in ("ADOPT", "TRIAL", "REJECT", "NEEDS-EVIDENCE")}
    verdicts = " · ".join(f"{k}: {v}" for k, v in counts.items())

page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Game dev tooling canvas</title>
<style>body{{font:14px system-ui;margin:24px;color:#e8dcc8;background:#1a0d0d}}h1{{color:#d4a24c}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #5a2a2a;padding:6px;vertical-align:top}}
th{{background:#3a1414;color:#d4a24c}}code{{color:#f0c070}}ul{{margin:0;padding-left:18px}}</style></head><body>
<h1>Magos Dominus · Game dev tooling canvas</h1>
<p>Target: game dev epic <code>ep_01m7h1qbqx5r4c5dr6np335310</code> (saved rev 3, 25 tickets, 3 sprints).
Updated {time.strftime('%Y-%m-%d %H:%M')}.</p>
<p><b>Critic verdict mentions:</b> {verdicts or 'none yet'}</p>
<table><tr><th>Acolyte</th><th>File</th><th>State</th><th>Size</th><th>Sections</th></tr>{''.join(rows)}</table>
</body></html>"""
(ROOT / "shrine.html").write_text(page)
