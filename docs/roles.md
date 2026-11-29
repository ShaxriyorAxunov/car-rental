# Rollar va dalillar (evidence)

Jamoa: **Shaxriyor Axunov** (@ShaxriyorAxunov), **Muhammadullo** (@AzamovMuhammad) va **Shohabbos** (@shoh31). Har bir rol ishi alohida `role:*` label bilan belgilangan issue va PR'larda, o'sha a'zoning commit'larida ko'rinadi.

| Rol | Hayotiy vaziyat | Nima qilindi | Dalil qayerda |
|---|---|---|---|
| **Tech Lead** — Shaxriyor Axunov | 5 ta yangi dasturchi keladi, kod yopiq joyda bo'lishi va auditor ko'ra olishi kerak | Repo yaratildi, sherik va o'qituvchi qo'shildi, `main` himoyalandi, PR'lar merge qilindi | Settings → Branches (himoya qoidasi), Settings → Collaborators, [CODEOWNERS](../.github/CODEOWNERS), Pull requests → Closed |
| **Product Owner / Scrum Master** — Shaxriyor Axunov | CEO: 2 haftada nima qilinadi, kim nima qilyapti, qachon tayyor? | Issue'lar, labellar, assignee'lar, Project board, stand-up'lar | Issues tab, Projects tab, [meetings.md](meetings.md), [issue shablonlari](../.github/ISSUE_TEMPLATE/) |
| **QA & Code Review Lead** — Muhammadullo | Tekshirilmagan o'zgarish mijoz backup'larini o'chirib yuborgan | PR shabloni, review checklist, har PR'da izoh, 16 ta avtomatik test (`role:qa`) | [PR shabloni](../.github/pull_request_template.md), [review-checklist.md](review-checklist.md), [tests/](../tests/), PR'lardagi review izohlari, Actions → test-results |
| **DevOps / Platform Engineer** — Shohabbos | Yangi xodim ilovani ishga tushirishga 2 kun sarfladi | Ilova skeleti, `.gitignore`, README run steps, Docker, CI/CD, Render'ga deploy, Kubernetes | [Dockerfile](../Dockerfile), [docker-compose.yml](../docker-compose.yml), [ci.yml](../.github/workflows/ci.yml), [k8s/](../k8s/), Actions tab (pipeline natijalari), Environments → production (deploy tarixi), ishlayotgan sayt |
| **Technical Writer & Security Champion** — Muhammadullo | Hamkor bank audit qiladi: kimda kirish bor, o'zgarishlar qanday tasdiqlanadi, kodda parol yo'qmi? | Team charter, kirish huquqlari, qarorlar jurnali, secret tekshiruvi | [team-charter.md](team-charter.md), [access.md](access.md), [decisions.md](decisions.md), [SECURITY.md](../SECURITY.md), [.gitleaks.toml](../.gitleaks.toml) |
