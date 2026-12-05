# Qarorlar jurnali (Architecture Decision Records)

Har bir muhim texnik qaror shu yerga yoziladi: kontekst, qaror, oqibat.

---

## ADR-001: Python + Flask tanlandi
- **Sana:** 2026-11-28 · **Kim:** Tech Lead, DevOps
- **Kontekst:** Jamoaning ko'pchiligi Python'ni biladi, API kichik.
- **Qaror:** Flask 3 + gunicorn.
- **Oqibat:** Tez ishga tushadi, test yozish oson. Katta yuklama uchun keyin qayta ko'rib chiqiladi.

## ADR-002: Ma'lumotlar xotirada (in-memory) saqlanadi
- **Sana:** 2026-11-28 · **Kim:** Tech Lead, PO
- **Kontekst:** Midterm maqsadi DevOps jarayoni, ma'lumotlar bazasi emas.
- **Qaror:** Hozircha dict'larda saqlaymiz; keyingi bosqichda PostgreSQL qo'shiladi.
- **Oqibat:** Pod qayta ishga tushsa ma'lumotlar o'chadi — bu demo uchun qabul qilinadi.

## ADR-003: `main` himoyalanadi, faqat PR orqali o'zgarish
- **Sana:** 2026-11-28 · **Kim:** Tech Lead, QA Lead
- **Kontekst:** Tekshirilmagan o'zgarish mijoz ma'lumotlarini o'chirishi mumkin.
- **Qaror:** PR majburiy + 1 ta approve + CI yashil + review muhokamalari hal qilinishi shart; admin ham chetlab o'ta olmaydi.
- **Oqibat:** Merge biroz sekinlashadi, lekin har bir o'zgarish tekshiriladi.

## ADR-004: CI/CD uchun GitHub Actions, image'lar uchun GHCR
- **Sana:** 2026-11-28 · **Kim:** DevOps
- **Kontekst:** Repo GitHub'da, qo'shimcha xizmat kerak emas.
- **Qaror:** GitHub Actions + GitHub Container Registry (`GITHUB_TOKEN` bilan, alohida parol yo'q).
- **Oqibat:** Tashqi secret saqlash shart emas.

## ADR-005: Secret tekshiruvi — gitleaks + GitHub secret scanning
- **Sana:** 2026-11-28 · **Kim:** Security Champion
- **Kontekst:** Hamkor bank auditi: kodda parol yo'qligini isbotlash kerak.
- **Qaror:** Har PR'da gitleaks; GitHub secret scanning va push protection yoqiladi.
- **Oqibat:** Secret topilsa merge bloklanadi.

## ADR-006: Kubernetes'da 2 replika, NodePort servis
- **Sana:** 2026-11-28 · **Kim:** DevOps
- **Kontekst:** O'quv klaster (minikube/kind), Ingress controller yo'q.
- **Qaror:** Deployment 2 replika, readiness/liveness probe, NodePort 30080.
- **Oqibat:** Bitta pod tushsa servis ishlashda davom etadi.

## ADR-007: 3 a'zo uchun rollar va aylanma review
- **Sana:** 2026-11-29 · **Kim:** Tech Lead, Muhammadullo, Shohabbos
- **Kontekst:** Jamoada 3 kishi, 5 ta rol. GitHub o'z PR'ingizni approve qilishga ruxsat bermaydi.
- **Qaror:** Shaxriyor Axunov — Tech Lead, PO; Muhammadullo — QA Lead, Tech Writer & Security; Shohabbos — DevOps.
  Har bir PR'ni muallifdan boshqa a'zo approve qiladi ("Required approvals" = 1), QA Lead asosiy reviewer.
- **Oqibat:** Kod muallifi va tekshiruvchi doim boshqa-boshqa odam; har bir rol o'z akkauntidan dalil qoldiradi.

## ADR-008: Bepul Render serveriga avtomatik deploy (CD)
- **Sana:** 2026-11-29 · **Kim:** DevOps, Tech Lead, Security Champion
- **Kontekst:** Ilova internetda ishlashi kerak; byudjet yo'q.
- **Qaror:** Render free web service (Dockerfile'dan build). CI `main`da testlar o'tgandan keyin deploy hook'ni
  chaqiradi va `/health`ni tekshiradi. Hook URL — GitHub Secret `RENDER_DEPLOY_HOOK`, sayt manzili — Variable `RENDER_URL`.
- **Oqibat:** Har merge avtomatik production'ga chiqadi; test qizil bo'lsa deploy bo'lmaydi. Bepul server uxlab qolishi mumkin.

## ADR-009: gunicorn 1 worker + 4 thread
- **Sana:** 2026-12-05 · **Kim:** DevOps, QA Lead
- **Kontekst:** Ma'lumotlar xotirada (ADR-002). 2 ta gunicorn worker'da har birining xotirasi alohida:
  `POST /cars` bitta worker'ga, `GET /cars` boshqasiga tushsa, mashina "yo'qolib" qoladi (sinovda 10 so'rovdan 6 tasi bo'sh qaytdi).
- **Qaror:** Dockerfile'da `--workers 1 --threads 4`. Bir jarayon, bir xotira, bir vaqtda 4 ta so'rov.
- **Oqibat:** Docker va Render'da ma'lumot barqaror. Kubernetes'dagi 2 replika ham alohida xotiraga ega — haqiqiy
  ishlatish uchun PostgreSQL kerak (keyingi sprint).
