# Code Review Checklist (QA Lead)

Har bir PR'da reviewer quyidagilarni tekshiradi va **kamida bitta aniq izoh** qoldiradi
(masalan: "`create_payment`da summa tekshirilmagan — noto'g'ri summa o'tib ketadi").

## Funksionallik
- [ ] PR issue'dagi vazifani to'liq bajaradimi?
- [ ] Noto'g'ri kirish (bo'sh maydon, manfiy narx, noto'g'ri sana) to'g'ri xato qaytaradimi (400/404/409)?
- [ ] Biznes qoidalari buzilmaganmi (ikki marta bron, ikki marta to'lov)?

## Xavfli o'zgarishlar ⚠️
- [ ] Ma'lumot **o'chiradigan** yoki ommaviy o'zgartiradigan kod bormi? Bo'lsa — alohida test va 2-reviewer.
- [ ] Migratsiya yoki konfiguratsiya o'zgarishi orqaga qaytariladimi (rollback)?

## Testlar
- [ ] Yangi kod uchun test yozilganmi?
- [ ] CI'da barcha testlar o'tdimi?

## Sifat
- [ ] Nomlar tushunarli, takror kod yo'q
- [ ] flake8 xatosiz

## Xavfsizlik
- [ ] Parol, token, `.env` commit qilinmagan
- [ ] gitleaks job yashil

## Review izohi namunalari
- ✅ "Overlap tekshiruvida chegara sanasi (`end == start`) uchun test qo'shing."
- ✅ "`daily_price` string bo'lib kelsa nima bo'ladi? Validatsiya kerak."
- ❌ "LGTM" (yolg'iz o'zi yetarli emas)

## Test natijalari
CI har ishga tushganda `test-results` artifact'ini saqlaydi (Actions → run → Artifacts).
Oxirgi lokal natija: **16 passed** (`pytest -v`).
