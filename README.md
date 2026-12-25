<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-header-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-header-light.svg" alt="Omar Alfarouk, backend .NET developer in Giza, Egypt" width="100%"></picture>

I build backend systems with ASP.NET Core, clean architecture and event-driven design, and I take them all the way to production: VPS, Nginx, SSL, CI/CD.

Most weeks look like this: a microservice that needs proper communication over RabbitMQ, an auth system that needs refresh tokens and role-based access, a Clean Architecture solution where someone put business logic in the controller. That is the work. I find it satisfying.

<a href="mailto:omaralfarouk646@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-email-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-email-light.svg" alt="Email me" width="134"></picture></a>&nbsp;&nbsp;<a href="https://www.linkedin.com/in/omar-alfarouk-252471251/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-linkedin-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-linkedin-light.svg" alt="LinkedIn" width="118"></picture></a>

## Projects

Each row is a real endpoint from the project. Click one to see what is behind it.

<details open>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-university-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-university-light.svg" alt="University Management: POST /exam/lectures/{lectureId}/quiz/submit" width="95%" align="absmiddle"></picture></summary>

A university platform split into 11 microservices behind a YARP gateway, with 10 separate databases. Submitting a quiz publishes an event over RabbitMQ, and the grade and notification services pick it up from there.

```http
POST /api/v1/exam/lectures/{lectureId}/quiz/submit
```

**Built with** .NET 8, YARP, RabbitMQ, MassTransit, SQL Server

**[Open the repo](https://github.com/OmarAlfar0uk/UniversityManagementSystemMicroservice)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/UniversityManagementSystemMicroservice/blob/HEAD/ExamService/Features/Quiz/Endpoints.cs)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-zakirpro-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-zakirpro-light.svg" alt="ZakirPro: PUT /attempts/{attemptId}/answers/{questionId}" width="95%" align="absmiddle"></picture></summary>

A school management API. Answers are saved during the exam, and a background service submits the attempt when time runs out. It also has Excel export, full audit logging and five user roles.

```http
PUT /api/v1/students/{studentId}/attempts/{attemptId}/answers/{questionId}
```

**Built with** .NET 10, Minimal APIs, EF Core, PostgreSQL, ClosedXML

**[Open the repo](https://github.com/OmarAlfar0uk/ZakirPro)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/ZakirPro/blob/HEAD/ZakirPro/Features/Students/Exams/SaveAnswer/Endpoint.cs)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-autismedu-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-autismedu-light.svg" alt="AutismEdu: GET /communicationcard/category/{category}" width="95%" align="absmiddle"></picture></summary>

A learning platform for children with autism: lessons, communication cards, activity and performance records, text to speech, and a chatbot built on Google Gemini.

```http
GET /api/CommunicationCard/category/{category}
```

**Built with** .NET 8, MediatR, EF Core, SQL Server, Google Gemini

**[Open the repo](https://github.com/OmarAlfar0uk/AutismEdu.API)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/AutismEdu.API/blob/HEAD/AutismEdu.API/Features/CommunicationCard/CommunicationCardController.cs)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-elearning-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-elearning-light.svg" alt="ELearning: POST /students/{studentId}/coins/grant" width="95%" align="absmiddle"></picture></summary>

A full e-learning API: tracks, batches, lectures, assignments, exams, submissions and student evaluation, with coins that reward progress.

```http
POST /api/v1/students/{studentId}/coins/grant
```

**Built with** .NET 8, Minimal APIs, MediatR, EF Core, SQL Server

**[Open the repo](https://github.com/OmarAlfar0uk/ELearning_Project)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/ELearning_Project/blob/HEAD/ELearningProject/Features/Coins/Endpoints.cs)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-nextginx-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-nextginx-light.svg" alt="NextGinX: PATCH /admin/leads/{id}" width="95%" align="absmiddle"></picture></summary>

A company site in English and Arabic. Every enquiry is saved as a lead, then assigned, tracked and exported from a small admin workspace.

```http
PATCH /api/admin/leads/{id}
```

**Built with** Next.js, TypeScript, Prisma, PostgreSQL

**[Open the repo](https://github.com/OmarAlfar0uk/NextGinX)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/NextGinX/blob/HEAD/src/app/api/admin/leads/%5Bid%5D/route.ts)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-baleno-dark.svg"><img src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/main/assets/api-baleno-light.svg" alt="Baleno: GET /site-content" width="95%" align="absmiddle"></picture></summary>

A restaurant menu that opens like a stage curtain, with a floating cart and an admin dashboard for publishing changes.

```http
GET /api/site-content
```

**Built with** React, TypeScript, Vite, Tailwind, Framer Motion

**[Open the repo](https://github.com/OmarAlfar0uk/baleno-cinematic-menu-main)** &nbsp;·&nbsp; [Read this endpoint](https://github.com/OmarAlfar0uk/baleno-cinematic-menu-main/blob/HEAD/api/site-content.js)

</details>


## Schemas

```json
{
  "backend":   ["ASP.NET Core 8 and 10", "Minimal APIs", "SignalR", "MediatR"],
  "patterns":  ["Clean Architecture", "Vertical Slices", "CQRS"],
  "data":      ["SQL Server", "PostgreSQL", "EF Core", "Dapper"],
  "messaging": ["RabbitMQ", "MassTransit"],
  "auth":      ["ASP.NET Core Identity", "JWT", "refresh tokens", "RBAC"],
  "devops":    ["Docker", "Nginx", "GitHub Actions", "Azure DevOps", "Ubuntu"],
  "ai":        ["Google Gemini"]
}
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/output/github-snake-dark.svg">
  <img alt="Contribution graph animation" src="https://raw.githubusercontent.com/OmarAlfar0uk/OmarAlfar0uk/output/github-snake.svg" width="100%">
</picture>
