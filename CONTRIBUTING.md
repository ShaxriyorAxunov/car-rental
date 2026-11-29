# Hissa qo'shish qoidalari

1. `main`ga to'g'ridan-to'g'ri push qilish **taqiqlangan** (branch protection).
2. Har bir ish issue'dan boshlanadi. Issue'siz PR qabul qilinmaydi.
3. Branch nomlari: `feature/12-booking-cancel`, `fix/15-payment-amount`, `docs/7-access`, `ci/9-docker`.
4. Commit xabarlari: `feat: ...`, `fix: ...`, `docs: ...`, `test: ...`, `ci: ...`.
5. PR shablonini to'liq to'ldiring va issue'ni bog'lang (`Closes #12`).
6. CI (lint, test, secret scan, docker, k8s) yashil bo'lishi shart.
7. Kamida **1 ta tasdiqlovchi review** va **kamida bitta aniq izoh** bo'lishi kerak
   ([review checklist](docs/review-checklist.md)).
8. Merge'ni Tech Lead qiladi ("Squash and merge").
9. Parol, token, `.env` fayllar hech qachon commit qilinmaydi ([SECURITY.md](SECURITY.md)).
