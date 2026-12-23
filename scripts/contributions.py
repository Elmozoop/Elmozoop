"""Draw the last year of GitHub contributions as a 3D landscape, with a snake that eats it (standard library only)."""
import html, pathlib, re, sys, urllib.request
from collections import deque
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


def hunt(cells, food, length=14):
    """Walk the grid to the nearest uneaten day each time, without crossing the snake's own body."""
    food, path = set(food), [min(cells)]
    food.discard(path[0])
    while food:
        body = set(path[-length:-1])
        for blocked in (body, set()):
            seen, queue, goal = {path[-1]: None}, deque([path[-1]]), None
            while queue and goal is None:
                x, y = here = queue.popleft()
                for step in ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)):
                    if step in cells and step not in seen and step not in blocked:
                        seen[step] = here
                        if step in food:
                            goal = step
                            break
                        queue.append(step)
            if goal:
                break
        if goal is None:
            break
        leg = []
        while goal != path[-1]:
            leg.append(goal)
            goal = seen[goal]
        path += leg[::-1]
        food -= set(leg)
    return path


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
    counts = {(x, y): n for x, col in weeks.items() for y, n in col}
    path = hunt(set(counts), [cell for cell, n in counts.items() if n])
    eaten = {}
    for i, cell in enumerate(path):
        eaten.setdefault(cell, i)
    step, wait, regrow = .1, .6, 3.2
    loop = wait + len(path) * step + regrow
    pc = lambda t: f"{t * 100 / loop:.2f}%"
    css, floor, out = [], "", []

    def block(x, y, z, k):
        a, b = .06, .94
        top_face = " ".join((pt(x + a, y + a, z), pt(x + b, y + a, z), pt(x + b, y + b, z), pt(x + a, y + b, z)))
        return (f'<path d="M{pt(x + a, y + b, z)}L{pt(x + b, y + b, z)}L{pt(x + b, y + b, 0)}L{pt(x + a, y + b, 0)}z" fill="{shade(k, .78)}"/>'
                f'<path d="M{pt(x + b, y + a, z)}L{pt(x + b, y + b, z)}L{pt(x + b, y + b, 0)}L{pt(x + b, y + a, 0)}z" fill="{shade(k, .6)}"/>'
                f'<polygon points="{top_face}" fill="{k}"/>')

    for (x, y), n in sorted(counts.items()):
        floor += block(x, y, 3, c["ground"])
        if n:
            size = (n / top) ** .6
            t, name = wait + eaten.get((x, y), len(path)) * step, f"e{x}_{y}"
            base = pt(x + .5, y + .5, 0).split(",")[1]
            css.append(f".{name}{{transform-origin:0 {base}px;animation:{name} {loop:.1f}s linear infinite}}@keyframes {name}{{0%,{pc(t - .05)}{{opacity:1;transform:none}}"
                       f"{pc(t + .16)},{pc(loop - 1.6)}{{opacity:0;transform:scaleY(0)}}{pc(loop - .5)},100%{{opacity:1;transform:none}}}}")
            out.append(f'<g class="{name}">{block(x, y, 9 + 85 * size, RAMP[min(4, int(size * 5))])}</g>')

    # every part of the snake follows the same route, a little later than the part before it
    spot = lambda cell: (ox + (cell[0] + .5) * ax + (cell[1] + .5) * bx, oy + (cell[0] + .5) * ay + (cell[1] + .5) * by - 9)
    sx, sy = spot(path[0])
    move = lambda cell: f"translate({spot(cell)[0] - sx:.1f}px,{spot(cell)[1] - sy:.1f}px)"
    frames = [f"0%{{opacity:0;transform:{move(path[0])}}}", f"{pc(wait - .5)}{{opacity:0;transform:{move(path[0])}}}", f"{pc(wait)}{{opacity:1;transform:{move(path[0])}}}"]
    for i in range(1, len(path) - 1):
        (x0, y0), (x1, y1), (x2, y2) = path[i - 1:i + 2]
        if (x1 - x0, y1 - y0) != (x2 - x1, y2 - y1):
            frames.append(f"{pc(wait + i * step)}{{transform:{move(path[i])}}}")
    end = wait + (len(path) - 1) * step
    frames += [f"{pc(end)}{{opacity:1;transform:{move(path[-1])}}}", f"{pc(end + .6)},100%{{opacity:0;transform:{move(path[-1])}}}"]
    css.append(f".s{{opacity:0;animation:s {loop:.1f}s linear infinite}}@keyframes s{{{''.join(frames)}}}")
    snake = ""
    rest = len(path) // 2  # where the snake lies for people who have animations turned off
    for i in range(27, -1, -1):
        size = 15 if i == 0 else 12 - i * .22
        lag = i * step / 2
        face = ""
        if i == 0:
            for side in (-6, 6):
                face += (f'<circle cx="{sx + side:.1f}" cy="{sy - 5:.1f}" r="5" fill="#ffffff" stroke="#14202a" stroke-width="1"/>'
                         f'<circle cx="{sx + side:.1f}" cy="{sy - 4:.1f}" r="2.4" fill="#14202a"/>')
            face += f'<path d="M{sx - 4:.1f},{sy + 5:.1f}q4,4 8,0" fill="none" stroke="#14202a" stroke-width="1.8" stroke-linecap="round"/>'
        colour = "#ff5fb0" if i == 0 or i % 6 >= 3 else "#ffffff"
        snake += (f'<g class="s" style="animation-delay:{lag:.3f}s;transform:{move(path[max(0, rest - i // 2)])}"><ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{size:.1f}" ry="{size * .88:.1f}" '
                  f'fill="{colour}" stroke="#14202a" stroke-width="1.4"/>{face}</g>')
    body = floor + "".join(out) + snake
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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 420" width="840" height="420" role="img" aria-label="{label}"><style>text{{font-family:{FONT}}}{''.join(css)}@media (prefers-reduced-motion:reduce){{g{{animation:none!important}}.s{{opacity:1}}}}</style><rect x="1" y="1" width="838" height="418" rx="20" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>{body}</svg>'''


if __name__ == "__main__":
    user, folder = sys.argv[1], pathlib.Path(sys.argv[2])
    days = load(user, sys.argv[3] if len(sys.argv) > 3 else None)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "contributions.svg").write_text(draw(days, THEME), encoding="utf-8")
    print(len(days), "days", sum(days.values()), "contributions")
