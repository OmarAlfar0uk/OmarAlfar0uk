"""Builds README.md and its images. Edit PROJECTS below, then run: python assets/build.py"""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).parent
RAW = "https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets"
GH = "https://github.com/OmarAlfar0uk"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

THEMES = {
    "light": dict(ink="#1f2328", mute="#59636e", badge="#ffffff", GET="#1668c7", POST="#1a7f4b", PUT="#b35900", PATCH="#0f766e"),
    "dark": dict(ink="#f0f6fc", mute="#a5adb8", badge="#0d1117", GET="#61affe", POST="#49cc90", PUT="#fca130", PATCH="#50e3c2"),
}

# slug, name, method, short path, full path, repo, endpoint file, description, stack
PROJECTS = [
    ("university", "University Management", "POST", "/exam/lectures/{lectureId}/quiz/submit", "/api/v1/exam/lectures/{lectureId}/quiz/submit",
     "UniversityManagementSystemMicroservice", "ExamService/Features/Quiz/Endpoints.cs",
     "A university platform split into 11 microservices behind a YARP gateway, with 10 separate databases. Submitting a quiz publishes an event over RabbitMQ, and the grade and notification services pick it up from there.",
     ".NET 8, YARP, RabbitMQ, MassTransit, SQL Server"),
    ("zakirpro", "ZakirPro", "PUT", "/attempts/{attemptId}/answers/{questionId}", "/api/v1/students/{studentId}/attempts/{attemptId}/answers/{questionId}",
     "ZakirPro", "ZakirPro/Features/Students/Exams/SaveAnswer/Endpoint.cs",
     "A school management API. Answers are saved during the exam, and a background service submits the attempt when time runs out. It also has Excel export, full audit logging and five user roles.",
     ".NET 10, Minimal APIs, EF Core, PostgreSQL, ClosedXML"),
    ("autismedu", "AutismEdu", "GET", "/communicationcard/category/{category}", "/api/CommunicationCard/category/{category}",
     "AutismEdu.API", "AutismEdu.API/Features/CommunicationCard/CommunicationCardController.cs",
     "A learning platform for children with autism: lessons, communication cards, activity and performance records, text to speech, and a chatbot built on Google Gemini.",
     ".NET 8, MediatR, EF Core, SQL Server, Google Gemini"),
    ("elearning", "ELearning", "POST", "/students/{studentId}/coins/grant", "/api/v1/students/{studentId}/coins/grant",
     "ELearning_Project", "ELearningProject/Features/Coins/Endpoints.cs",
     "A full e-learning API: tracks, batches, lectures, assignments, exams, submissions and student evaluation, with coins that reward progress.",
     ".NET 8, Minimal APIs, MediatR, EF Core, SQL Server"),
    ("nextginx", "NextGinX", "PATCH", "/admin/leads/{id}", "/api/admin/leads/{id}",
     "NextGinX", "src/app/api/admin/leads/%5Bid%5D/route.ts",
     "A company site in English and Arabic. Every enquiry is saved as a lead, then assigned, tracked and exported from a small admin workspace.",
     "Next.js, TypeScript, Prisma, PostgreSQL"),
    ("baleno", "Baleno", "GET", "/site-content", "/api/site-content",
     "baleno-cinematic-menu-main", "api/site-content.js",
     "A restaurant menu that opens like a stage curtain, with a floating cart and an admin dashboard for publishing changes.",
     "React, TypeScript, Vite, Tailwind, Framer Motion"),
]


def svg(w, h, label, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">\n{body}\n</svg>\n'


def header(c):
    pill = lambda x, w, s, col: (f'<rect x="{x}" y="19" width="{w}" height="24" rx="12" fill="{col}"/>'
                                 f'<text x="{x+w/2}" y="36" text-anchor="middle" font-size="14" font-weight="700" fill="{c["badge"]}">{s}</text>')
    return svg(640, 112, "Omar Alfarouk, backend .NET developer", f'''<g font-family="{SANS}">
<text x="0" y="56" font-size="50" font-weight="700" letter-spacing="-1.3" fill="{c["ink"]}">Omar Alfarouk</text>
{pill(362, 54, ".NET", c["mute"])}{pill(422, 42, "C#", c["POST"])}
<text x="1" y="92" font-size="21" fill="{c["mute"]}">Backend .NET developer in Giza, Egypt</text></g>''')


def button(c, label, w, icon):
    g = c["POST"]
    return svg(w, 40, label, f'''<rect x="1" y="1" width="{w-2}" height="38" rx="5" fill="none" stroke="{g}" stroke-width="2"/>
<text x="16" y="26" font-family="{SANS}" font-size="16" font-weight="700" fill="{g}">{label}</text>
<g transform="translate({w-34} 11)" fill="none" stroke="{g}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{icon}</g>''')


def row(c, name, method, path):
    k = c[method]
    return svg(640, 64, f"{method} {path}: {name}", f'''<rect x="1" y="3" width="638" height="58" rx="6" fill="{k}" fill-opacity=".1" stroke="{k}" stroke-width="1.5"/>
<rect x="8" y="10" width="80" height="44" rx="4" fill="{k}"/>
<text x="48" y="38" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{c["badge"]}">{method}</text>
<text x="104" y="28" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["ink"]}">{escape(name)}</text>
<text x="104" y="49" font-family="{MONO}" font-size="15.5" fill="{c["mute"]}">{escape(path)}</text>''')


def picture(name, alt, width, attrs=""):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{RAW}/{name}-dark.svg">'
            f'<img src="{RAW}/{name}-light.svg" alt="{escape(alt)}" width="{width}"{attrs}></picture>')


def details(i, p):
    slug, name, method, short, full, repo, file, text, stack = p
    return f'''<details{" open" if i == 0 else ""}>
<summary>{picture("api-" + slug, f"{name}: {method} {short}", "95%", ' align="absmiddle"')}</summary>

{text}

```http
{method} {full}
```

**Built with** {stack}

**[Open the repo]({GH}/{repo})** &nbsp;·&nbsp; [Read this endpoint]({GH}/{repo}/blob/HEAD/{file})

</details>
'''


ENVELOPE = '<rect x="0" y="2" width="18" height="14" rx="2"/><path d="M1 4l8 6 8-6"/>'
ARROW = '<path d="M4 14L15 3M7 3h8v8"/>'

for theme, c in THEMES.items():
    images = {"api-header": header(c), "api-email": button(c, "Email me", 134, ENVELOPE), "api-linkedin": button(c, "LinkedIn", 118, ARROW)}
    images.update({"api-" + p[0]: row(c, p[1], p[2], p[3]) for p in PROJECTS})
    for name, content in images.items():
        (ASSETS / f"{name}-{theme}.svg").write_text(content, encoding="utf-8", newline="\n")

README = f'''{picture("api-header", "Omar Alfarouk, backend .NET developer in Giza, Egypt", "100%")}

I build backend systems with ASP.NET Core, clean architecture and event-driven design, and I take them all the way to production: VPS, Nginx, SSL, CI/CD.

Most weeks look like this: a microservice that needs proper communication over RabbitMQ, an auth system that needs refresh tokens and role-based access, a Clean Architecture solution where someone put business logic in the controller. That is the work. I find it satisfying.

<a href="mailto:omaralfarouk646@gmail.com">{picture("api-email", "Email me", 134)}</a>&nbsp;&nbsp;<a href="https://www.linkedin.com/in/omar-alfarouk-252471251/">{picture("api-linkedin", "LinkedIn", 118)}</a>

## Projects

Each row is a real endpoint from the project. Click one to see what is behind it.

{"".join(details(i, p) + chr(10) for i, p in enumerate(PROJECTS))}
## Schemas

```json
{{
  "backend":   ["ASP.NET Core 8 and 10", "Minimal APIs", "SignalR", "MediatR"],
  "patterns":  ["Clean Architecture", "Vertical Slices", "CQRS"],
  "data":      ["SQL Server", "PostgreSQL", "EF Core", "Dapper"],
  "messaging": ["RabbitMQ", "MassTransit"],
  "auth":      ["ASP.NET Core Identity", "JWT", "refresh tokens", "RBAC"],
  "devops":    ["Docker", "Nginx", "GitHub Actions", "Azure DevOps", "Ubuntu"],
  "ai":        ["Google Gemini"]
}}
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/output/github-snake-dark.svg">
  <img alt="Contribution graph animation" src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/output/github-snake.svg" width="100%">
</picture>
'''
(ASSETS.parent / "README.md").write_text(README, encoding="utf-8", newline="\n")
