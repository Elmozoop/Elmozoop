"""Draw the last year of GitHub contributions as a 3D landscape (standard library only)."""
import html, pathlib, re, sys, urllib.request
from datetime import date, timedelta

FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif"
THEME = dict(bg="#0e141b", line="#2a3540", text="#f7f2e8", muted="#b4bec8", ground="#22303a")
RAMP = ["#27a994", "#6dbb6c", "#f2c14b", "#f28a3a", "#dd5638"]


def shade(colour, k):
    return "#" + "".join(f"{min(255, int(int(colour[i:i + 2], 16) * k)):02x}" for i in (1, 3, 5))


def load(user, source=None):
    if source:
        page = pathlib.Path(source).read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(f"https://github.com/users/{user}/contributions", headers={"User-Agent": "profile-readme"})
        page = urllib.request.urlopen(req, timeout=30).read().decode()
    ids = {i: date.fromisoformat(d) for d, i in re.findall(r'data-date="([\d-]+)" id="([^"]+)"', page)}
    counts = {ids[i]: 0 if n == "No" else int(n.replace(",", ""))
              for i, n in re.findall(r'<tool-tip[^>]* for="([^"]+)"[^>]*>\s*(No|[\d,]+) contribution', page) if i in ids}
    if len(counts) < 300:
        raise SystemExit(f"only {len(counts)} days found, keeping the previous image")
    return dict(sorted(counts.items()))


def draw(days, c):
    first = min(days)
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    top = max(max(days.values()), 1)
    ax, ay, bx, by, ox, oy = 13.4, 2.7, -8.5, 8.5, 92, 178
    pt = lambda x, y, z: f"{ox + x * ax + y * bx:.1f},{oy + x * ay + y * by - z:.1f}"
    weeks, months, seen = {}, [], None
    for d, n in days.items():
        weeks.setdefault((d - start).days // 7, []).append(((d - start).days % 7, n))
        if d.day == 1:
            months.append(((d - start).days // 7, d.strftime("%b")))
    out = []
    for x, col in sorted(weeks.items()):
        g, tops = "", ""
        for y, n in sorted(col):
            z = 3 if not n else 9 + 85 * (n / top) ** .6
            k = c["ground"] if not n else RAMP[min(4, int((n / top) ** .6 * 5))]
            a, b, e = .06, .94, .94
            top_face = " ".join((pt(x + a, y + a, z), pt(x + b, y + a, z), pt(x + b, y + e, z), pt(x + a, y + e, z)))
            g += f'<path d="M{pt(x + a, y + e, z)}L{pt(x + b, y + e, z)}L{pt(x + b, y + e, 0)}L{pt(x + a, y + e, 0)}z" fill="{shade(k, .78)}"/>'
            g += f'<path d="M{pt(x + b, y + a, z)}L{pt(x + b, y + e, z)}L{pt(x + b, y + e, 0)}L{pt(x + b, y + a, 0)}z" fill="{shade(k, .6)}"/>'
            g += f'<polygon points="{top_face}" fill="{k}"/>'
            if n:
                g += f'<polygon points="{top_face}" fill="#fff" class="w" style="animation-delay:{x * .09:.2f}s"/>'
        out.append(g)
    body = "".join(out)
    for x, m in months:
        px, py = (float(v) for v in pt(x, 7.9, 0).split(","))
        body += f'<text x="{px:.0f}" y="{py + 14:.0f}" font-size="16" fill="{c["muted"]}">{m}</text>'
    total, active, run, best = sum(days.values()), sum(n > 0 for n in days.values()), 0, 0
    for n in days.values():
        run = run + 1 if n else 0
        best = max(best, run)
    stats = [(f"{total:,}", "contributions"), (str(active), "active days"), (str(best), "day best streak")]
    for i, (n, label) in enumerate(stats):
        body += f'<text x="{40 + i * 190}" y="66" font-size="44" font-weight="800" fill="{c["text"]}">{n}</text><text x="{41 + i * 190}" y="92" font-size="19" fill="{c["muted"]}">{label}</text>'
    label = html.escape(f"{total} contributions in the last year, {active} active days, best streak {best} days")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 420" width="840" height="420" role="img" aria-label="{label}"><style>text{{font-family:{FONT}}}.w{{opacity:0;animation:w 9s ease-in-out infinite}}@keyframes w{{0%,12%,100%{{opacity:0}}6%{{opacity:.55}}}}@media (prefers-reduced-motion:reduce){{.w{{animation:none}}}}</style><rect x="1" y="1" width="838" height="418" rx="20" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>{body}</svg>'''


if __name__ == "__main__":
    user, folder = sys.argv[1], pathlib.Path(sys.argv[2])
    days = load(user, sys.argv[3] if len(sys.argv) > 3 else None)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "contributions.svg").write_text(draw(days, THEME), encoding="utf-8")
    print(len(days), "days", sum(days.values()), "contributions")
