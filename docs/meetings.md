# Uchrashuvlar (Stand-up va Sprint)

Format: 10 daqiqa (yuzma-yuz yoki Telegram). Har bir a'zo:
**kecha nima qildim / bugun nima qilaman / to'siq bormi?** Natija shu faylga yoziladi.

---

## Sprint 1 Planning — 2026-11-29
**Qatnashdi:** Shaxriyor Axunov, Muhammadullo, Shohabbos
**Sprint maqsadi:** Car Rental API'ning ishlaydigan versiyasi, CI/CD, Docker va Kubernetes bilan.

| Issue | Vazifa | Mas'ul | Label |
|---|---|---|---|
| #1 | Repo yaratish va `main`ni himoyalash | Shaxriyor Axunov | `role:tech-lead`, `setup` |
| #2 | Ilova skeleti, `.gitignore`, README run steps | Shohabbos | `role:devops` |
| #3 | Cars API | Shohabbos | `feature` |
| #4 | Bookings API (narx, band sanalar) | Shohabbos | `feature` |
| #5 | Payments API | Shohabbos | `feature` |
| #6 | Maintenance API | Shohabbos | `feature` |
| #7 | PR shabloni va review checklist | Muhammadullo | `role:qa` |
| #8 | Avtomatik testlar | Muhammadullo | `role:qa`, `test` |
| #9 | Dockerfile va docker-compose | Shohabbos | `role:devops` |
| #10 | CI/CD workflow va Render'ga deploy | Shohabbos | `role:devops`, `ci` |
| #11 | Kubernetes manifestlari | Shohabbos | `role:devops` |
| #12 | Team charter, access.md, decisions.md | Muhammadullo | `role:security`, `docs` |
| #13 | Secret scanning (gitleaks + GitHub) | Muhammadullo | `role:security` |
| #14 | Issue'lar, labellar, Project board, meetings.md | Shaxriyor Axunov | `role:po` |

**Kelishuv:** har PR'ni muallifdan boshqa a'zo approve qiladi, merge'ni Tech Lead qiladi.

---

## Ish kuni yakuni — 2026-11-29
- **Bajarildi:** repo va `main` himoyasi, 14 issue, board; PR #15 (README), #16 (testlar), #17 (security docs), #18 (ilova).
- **To'siq 1:** Docker/CI PR (#19) noto'g'ri akkauntdan ochilib qoldi (brauzerda boshqa a'zoning sessiyasi ochiq edi).
  **Yechim:** #19 yopildi, PR muallifning o'z akkauntidan qayta ochildi.
- **To'siq 2:** brauzer orqali papka yuklashda nuqta bilan boshlanadigan fayllar (`.flake8`, `.github/`) tushib qoldi.
  **Yechim:** ular "Create new file" orqali alohida qo'shildi; review'da fayllar soni tekshiriladi.
- **To'siq 3:** Render akkauntiga kirish vaqtincha bloklandi. **Yechim:** deploy hook keyin qo'shiladi; CI hook yo'q bo'lsa deploy'ni o'tkazib yuboradi.

## Stand-up — shablon (keyingi stand-up uchun nusxa oling)
- **Shaxriyor Axunov:**
- **Muhammadullo:**
- **Shohabbos:**

---

## Sprint 1 Review va Retro — 2026-12-05
**Bajarildi:** 14/14 issue (hammasi yopilgan), 7 ta PR merge qilindi, ilova Render'da ishlayapti.
**Yaxshi bo'ldi:** branch himoyasi tekshirilmagan kodni `main`ga kiritmadi; CI har PR'da ishlaydi.
**Yaxshilash kerak:** har kim faqat o'z akkauntidan ishlashi; fayllar sonini PR'da tekshirish;
PR #21 branch'ida `tests/` yo'qligi uchun CI qizil edi — keyingi safar branch'ni avval `main` bilan yangilab, yashil bo'lgach merge qilamiz.
Demo vaqtida topildi: gunicorn 2 worker bilan xotiradagi ma'lumot worker'lar orasida bo'linib ketardi → 1 worker + 4 thread (ADR-009).
**Keyingi sprint:** PostgreSQL, foydalanuvchi autentifikatsiyasi.

> ✏️ Har stand-up'dan keyin shu faylni PR orqali yangilang.
