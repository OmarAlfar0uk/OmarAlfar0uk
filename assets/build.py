"""Builds the profile README images. Edit the text below, then run: python assets/build.py"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

# ink, muted text, lines, node fill, request (purple), event (orange)
THEMES = {
    "light": dict(ink="#1f2328", mute="#59636e", line="#d1d9e0", fill="#f6f8fa", req="#512bd4", ev="#d4500a"),
    "dark": dict(ink="#f0f6fc", mute="#9198a1", line="#3d444d", fill="#151b23", req="#a78bfa", ev="#ff8a3d"),
}


def header(c):
    def node(x, y, w, label):
        return (f'<rect x="{x}" y="{y-19}" width="{w}" height="38" rx="8" fill="{c["fill"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
                f'<text x="{x+w/2}" y="{y+5}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{c["ink"]}">{label}</text>')

    def curve(x1, y1, x2, y2):
        m = (x1 + x2) / 2
        return f"M{x1} {y1}C{m} {y1} {m} {y2} {x2} {y2}"

    # Real flow from UniversityManagementSystemMicroservice: ExamService publishes
    # IQuizCompleted, GradeService and NotificationService consume it.
    ys = {"auth": 62, "exam": 136, "academic": 210}
    entry = "M352 136H384"
    to = {k: curve(480, 136, 514, y) for k, y in ys.items()}
    publish = {k: f"M606 {y}H640" for k, y in ys.items()}
    out = {k: curve(668, 136, 716, y) for k, y in (("grade", 99), ("notification", 173))}

    base = "".join(f'<path d="{d}"/>' for d in [entry, *to.values(), *publish.values(), *out.values()])
    pulses = ""
    for i, k in enumerate(("exam", "auth", "academic")):
        delay = f"animation-delay:{i*2.4:.1f}s"
        still = " still" if k == "exam" else ""
        pulses += f'<path class="p a{still}" style="{delay}" d="{entry}" pathLength="100" stroke="{c["req"]}"/>'
        pulses += f'<path class="p b{still}" style="{delay}" d="{to[k]}" pathLength="100" stroke="{c["req"]}"/>'
    pulses += f'<path class="p c still" d="{publish["exam"]}" pathLength="100" stroke="{c["ev"]}"/>'
    pulses += "".join(f'<path class="p d still" d="{d}" pathLength="100" stroke="{c["ev"]}"/>' for d in out.values())

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 272" width="880" height="272" role="img" aria-label="Omar Alfarouk, backend .NET developer">
<style>
.p{{fill:none;stroke-width:4;stroke-dasharray:34 300;stroke-dashoffset:36;animation:7.2s linear infinite both}}
.a{{animation-name:a}}.b{{animation-name:b}}.c{{animation-name:c}}.d{{animation-name:d}}
@keyframes a{{0%{{stroke-dashoffset:36}}9%,100%{{stroke-dashoffset:-102}}}}
@keyframes b{{0%,8%{{stroke-dashoffset:36}}20%,100%{{stroke-dashoffset:-102}}}}
@keyframes c{{0%,24%{{stroke-dashoffset:36}}34%,100%{{stroke-dashoffset:-102}}}}
@keyframes d{{0%,37%{{stroke-dashoffset:36}}50%,100%{{stroke-dashoffset:-102}}}}
@media (prefers-reduced-motion:reduce){{.p{{animation:none}}.still{{stroke-width:2.5;stroke-dasharray:none}}}}
</style>
<g font-family="{SANS}">
<text x="0" y="112" font-size="60" font-weight="700" letter-spacing="-1.8" fill="{c["ink"]}">Omar</text>
<text x="0" y="172" font-size="60" font-weight="700" letter-spacing="-1.8" fill="{c["ink"]}">Alfarouk</text>
<text x="2" y="212" font-size="21" fill="{c["mute"]}">Backend .NET developer</text>
</g>
<g fill="none" stroke="{c["line"]}" stroke-width="1.5">{base}</g>
{pulses}
<circle cx="346" cy="136" r="5" fill="{c["req"]}"/>
{node(384, 136, 96, "gateway")}
{"".join(node(514, y, 92, k) for k, y in ys.items())}
<rect x="640" y="36" width="28" height="200" rx="14" fill="{c["fill"]}" stroke="{c["ev"]}" stroke-width="1.5"/>
<text transform="translate(659 136) rotate(-90)" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{c["ink"]}">RabbitMQ</text>
{node(716, 99, 136, "grade")}
{node(716, 173, 136, "notification")}
<g font-family="{SANS}" font-size="15" fill="{c["mute"]}">
<path d="M384 257h20" stroke="{c["req"]}" stroke-width="4"/><text x="412" y="262">request</text>
<path d="M528 257h20" stroke="{c["ev"]}" stroke-width="4"/><text x="556" y="262">quiz completed event</text>
</g>
</svg>
'''


def glyphs(c):
    s = f'fill="none" stroke="{c["mute"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    r, e = c["req"], c["ev"]
    dots = "".join(f'<path d="M24 24L{x} {y}"/><circle cx="{x}" cy="{y}" r="3.5" fill="{c["fill"]}"/>'
                   for x, y in ((24, 5), (40.5, 14.5), (40.5, 33.5), (24, 43), (7.5, 33.5), (7.5, 14.5)))
    return {
        "university": f'<g {s}>{dots}<circle cx="24" cy="24" r="6" fill="{r}" stroke="none"/></g>',
        "zakirpro": f'<g {s}><circle cx="24" cy="26" r="18"/><path d="M19 3h10M24 3v5"/><path d="M24 15v11l7 5" stroke="{r}" stroke-width="3"/></g>',
        "autismedu": f'<g {s}><rect x="4" y="10" width="24" height="30" rx="4"/><rect x="18" y="6" width="26" height="32" rx="4" fill="{c["fill"]}"/><path d="M25 24c2 5 10 5 12 0" stroke="{r}" stroke-width="3"/><path d="M27 16v1M35 16v1" stroke="{r}" stroke-width="3"/></g>',
        "elearning": f'<g {s}><path d="M5 40V29h12V20h12V11h14v29z"/><circle cx="36" cy="25" r="4.5" fill="{e}" stroke="none"/></g>',
        "nextginx": f'<g {s}><rect x="3" y="7" width="42" height="34" rx="4"/><path d="M3 16h42M24 16v25"/><path d="M9 24h9M9 31h6" stroke="{r}" stroke-width="3"/><path d="M39 24h-9M39 31h-6" stroke="{e}" stroke-width="3"/></g>',
        "baleno": f'<g {s}><path d="M3 6h42"/><path d="M6 6c0 16-1 26-2 36h9c4-10 6-22 6-36M42 6c0 16 1 26 2 36h-9c-4-10-6-22-6-36"/><path d="M21 34h6" stroke="{e}" stroke-width="3"/></g>',
    }


# slug: (title, description lines, tech line)
CARDS = {
    "university": ("University Management", ["11 microservices behind a YARP gateway,", "talking over RabbitMQ, with 10 separate", "databases."], ".NET 8, MassTransit, SQL Server"),
    "zakirpro": ("ZakirPro", ["School management API. Submits exams", "automatically when time runs out, exports", "to Excel and keeps a full audit log."], ".NET 10, EF Core, PostgreSQL"),
    "autismedu": ("AutismEdu", ["Learning platform for children with autism:", "lessons, communication cards, text to", "speech and an AI chatbot."], "ASP.NET Core, Google Gemini"),
    "elearning": ("ELearning", ["Tracks, batches, lectures, assignments", "and exams, with a coin system that", "rewards student progress."], "ASP.NET Core, EF Core"),
    "nextginx": ("NextGinX", ["Company site in English and Arabic. Every", "enquiry becomes a lead in a small admin", "workspace for the sales team."], "Next.js, TypeScript, PostgreSQL"),
    "baleno": ("Baleno", ["Restaurant menu that opens like a stage", "curtain, with a floating cart and an", "admin dashboard."], "React, TypeScript, Framer Motion"),
}


def card(slug, c):
    title, lines, tech = CARDS[slug]
    body = "".join(f'<text x="22" y="{76+i*23}" font-size="16" fill="{c["mute"]}">{escape(l)}</text>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 186" width="400" height="186" role="img" aria-label="{escape(title)}">
<rect x="1" y="1" width="398" height="178" rx="10" fill="{c["fill"]}" stroke="{c["line"]}" stroke-width="1.5"/>
<g font-family="{SANS}"><text x="22" y="43" font-size="22" font-weight="600" fill="{c["ink"]}">{escape(title)}</text>
{body}
<text x="22" y="158" font-size="15" font-weight="600" fill="{c["req"]}">{escape(tech)}</text></g>
<g transform="translate(334 16) scale(.9)">{glyphs(c)[slug]}</g>
</svg>
'''


for theme, colors in THEMES.items():
    (OUT / f"header-{theme}.svg").write_text(header(colors), encoding="utf-8", newline="\n")
    for slug in CARDS:
        (OUT / f"{slug}-{theme}.svg").write_text(card(slug, colors), encoding="utf-8", newline="\n")
