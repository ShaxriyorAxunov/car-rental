# Jamoa nizomi (Team Charter)

## Loyiha maqsadi
Avtomobil ijarasi uchun kichik REST API yaratish va uni DevOps amaliyotlari bilan
(himoyalangan main, PR review, CI/CD, Docker, Kubernetes, xavfsizlik) yetkazib berish.

## Jamoa va mas'uliyat

Jamoada **3 a'zo**. Har biri o'z rollari bo'yicha alohida branch'da ishlaydi, o'z akkauntidan
commit qiladi va boshqa a'zoning PR'ini review qiladi ("to'rt ko'z" tamoyili).

| Rol | A'zo | Mas'uliyat | Label |
|---|---|---|---|
| Tech Lead | Shaxriyor Axunov (@ShaxriyorAxunov) | Repo, kirish huquqlari, branch himoyasi, yakuniy merge, nizolar | `role:tech-lead` |
| Product Owner / Scrum Master | Shaxriyor Axunov | Backlog, issue'lar, board, stand-up | `role:po` |
| QA & Code Review Lead | Muhammadullo (@AzamovMuhammad) | Testlar, PR shabloni, review, sifat standarti | `role:qa` |
| Technical Writer & Security Champion | Muhammadullo | Charter, kirish nazorati, qarorlar, secret tekshiruvi | `role:security` |
| DevOps / Platform Engineer | Shohabbos (@shoh31) | Ilova skeleti, Docker, CI/CD, Kubernetes | `role:devops` |

### Ish taqsimoti va review

| PR | Muallif | Reviewer (approve) | Fayllar |
|---|---|---|---|
| `feature/2-app-skeleton` | Shohabbos | Muhammadullo | `app/`, `requirements*.txt`, `Makefile`, `.env.example` |
| `qa/7-tests-and-review` | Muhammadullo | Shohabbos | `tests/`, `.github/pull_request_template.md`, `docs/review-checklist.md` |
| `devops/9-docker-ci-k8s` | Shohabbos | Muhammadullo | `Dockerfile`, `docker-compose.yml`, `.github/workflows/`, `k8s/` |
| `docs/12-security-docs` | Muhammadullo | Shaxriyor Axunov | `docs/team-charter.md`, `docs/access.md`, `docs/decisions.md`, `SECURITY.md`, `.gitleaks.toml`, `CODEOWNERS` |
| `po/14-board-and-meetings` | Shaxriyor Axunov | Muhammadullo | `docs/meetings.md`, `.github/ISSUE_TEMPLATE/`, `scripts/` |

**Review qoidasi:** hech kim o'z PR'ini approve qilmaydi. Merge'ni Tech Lead qiladi.

## Kelishuvlar
- **Muloqot:** Telegram (tezkor savollar), barcha qarorlar GitHub issue/PR'da yoziladi.
- **Stand-up:** haftada 3 marta, 10 daqiqa: *kecha nima qildim / bugun nima qilaman / nima to'sqinlik qilyapti*.
- **Sprint:** 2 hafta. Sprint boshida planning, oxirida review + retro.
- **Definition of Done:** kod PR orqali kirgan, CI yashil, boshqa a'zo approve bergan va aniq izoh qoldirgan, test yozilgan, hujjat yangilangan.
- **Javob berish vaqti:** review so'rovi 24 soat ichida ko'rib chiqiladi.
- **Nizolar:** avval PR/issue'da muhokama; kelishilmasa Tech Lead qaror qiladi va
  [decisions.md](decisions.md)ga yoziladi.
- **Xavfsizlik:** hech kim parol/token'ni kodga yozmaydi; shubha bo'lsa Security Champion'ga aytiladi.

## Imzolar
Har bir a'zo ushbu fayl kiritilgan PR'ga izoh/approve qoldirib rozilik bildiradi.
