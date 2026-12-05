# Kirish huquqlari (Access Control)

> Auditor savoli: **kimda qanday kirish bor va nima uchun?**

## Repository huquqlari

| Kim | GitHub | Huquq (role) | Sabab |
|---|---|---|---|
| Shaxriyor Axunov — Tech Lead, PO | @ShaxriyorAxunov | Admin (owner) | Repo egasi, sozlamalar, merge |
| Muhammadullo — QA Lead, Tech Writer & Security | @AzamovMuhammad | Write | Testlar, hujjatlar, PR review |
| Shohabbos — DevOps / Platform Engineer | @shoh31 | Write | Ilova, CI/CD, Docker, k8s |
| O'qituvchi | @TEACHER_USERNAME | Read | Audit va baholash |

**Eng kam huquq tamoyili (least privilege):** faqat Tech Lead Admin. Boshqa a'zolar Write, o'qituvchi Read.
Branch protection admin'ga ham qo'llanadi ("Do not allow bypassing"), shuning uchun repo egasi ham `main`ga faqat PR orqali yoza oladi.

## O'zgarishlar qanday tasdiqlanadi
1. Barcha o'zgarishlar PR orqali (`main`ga push bloklangan).
2. Kamida 1 ta approve majburiy — boshqa a'zodan (o'z PR'ingizni approve qilib bo'lmaydi).
3. CI status check'lari yashil bo'lishi shart.
4. Yangi commit kelsa eski approve bekor bo'ladi.
5. Barcha review muhokamalari hal qilinishi shart ("Require conversation resolution").
6. Merge'ni Tech Lead qiladi.

## Maxfiy ma'lumotlar
- GitHub Actions secrets: faqat Admin (Tech Lead) qo'sha/o'zgartira oladi. Ishlatiladi: `GITHUB_TOKEN` (avtomatik), `RENDER_DEPLOY_HOOK` (deploy).
- Render akkaunti: DevOps boshqaradi; deploy hook URL faqat shaxsiy xabarda Tech Lead'ga beriladi, chatga/kodga yozilmaydi.
- Lokal `.env` fayllar git'ga tushmaydi.

## Kirish huquqlarini ko'rib chiqish
Har sprint oxirida Security Champion ushbu jadvalni Settings → Collaborators bilan solishtiradi.

| Sana | Kim tekshirdi | Natija |
|---|---|---|
| 2026-12-05 | Muhammadullo | Jadval va GitHub sozlamalari mos |
