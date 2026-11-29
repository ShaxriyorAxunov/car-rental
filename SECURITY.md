# Xavfsizlik siyosati

## Maxfiy ma'lumotlar (secrets)
- Parol, API kalit va tokenlar **kodda saqlanmaydi**. Lokal uchun `.env` (git'ga tushmaydi,
  `.gitignore`da), CI uchun **GitHub → Settings → Secrets and variables → Actions**.
- Namuna: [.env.example](.env.example) — faqat haqiqiy bo'lmagan qiymatlar.
- CI'da har bir PR'da **gitleaks** ishlaydi; secret topilsa pipeline qizil bo'ladi va merge bloklanadi.
- GitHub'ning **Secret scanning** va **Push protection** funksiyalari yoqilgan
  (Settings → Code security).

## Agar secret tasodifan commit qilinsa
1. Darhol kalitni **bekor qiling / almashtiring** (rotate) — tarixdan o'chirish yetarli emas.
2. Security Champion va Tech Lead'ga xabar bering.
3. Hodisani [docs/decisions.md](docs/decisions.md)ga yozing.

## Zaiflik haqida xabar berish
Security Champion'ga (README'dagi jamoa jadvaliga qarang) yozing yoki
**Security → Report a vulnerability** orqali maxfiy xabar yuboring. Ochiq issue ochmang.
