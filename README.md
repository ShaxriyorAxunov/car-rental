# 🚗 Car Rental API — Avtomobil ijarasi xizmati

[![CI/CD](https://github.com/ShaxriyorAxunov/car-rental/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaxriyorAxunov/car-rental/actions/workflows/ci.yml)

DevOps midterm jamoaviy loyihasi. Kichik REST API: **mashinalar (car)**, **bron (booking)**,
**to'lov (payment)** va **texnik xizmat (maintenance)**. Loyiha maqsadi — kod emas, balki
jamoaviy DevOps jarayoni: himoyalangan `main`, PR + review, CI/CD, Docker, Kubernetes,
hujjatlar va xavfsizlik.

## Jamoa

Jamoada **3 a'zo**. Har bir a'zo o'z GitHub akkauntidan commit va PR qiladi, PR'larni esa
boshqa a'zo review qilib approve beradi (aylanma review).

| Rol | Kim | Asosiy dalil (evidence) |
|---|---|---|
| Tech Lead | Shaxriyor Axunov (@ShaxriyorAxunov) | Branch protection, collaborators, merge'lar |
| Product Owner / Scrum Master | Shaxriyor Axunov (@ShaxriyorAxunov) | Issue'lar, labellar, Project board, [docs/meetings.md](docs/meetings.md) |
| QA & Code Review Lead | Muhammad Azamov (@AzamovMuhammad) | [PR shabloni](.github/pull_request_template.md), [review checklist](docs/review-checklist.md), [testlar](tests/), PR review'lar |
| Technical Writer & Security Champion | Muhammad Azamov (@AzamovMuhammad) | [Team charter](docs/team-charter.md), [access.md](docs/access.md), [decisions.md](docs/decisions.md), [SECURITY.md](SECURITY.md) |
| DevOps / Platform Engineer | shoh31 (@shoh31) | [app/](app/), [Dockerfile](Dockerfile), [CI/CD](.github/workflows/ci.yml), [k8s/](k8s/) |

Har bir rol nima qilgani va dalili qayerda ekanligi: [docs/roles.md](docs/roles.md).

## ⚡ Tez ishga tushirish (yangi xodim uchun — 1 buyruq)

Kerak: Docker o'rnatilgan bo'lsin.

```bash
git clone https://github.com/ShaxriyorAxunov/car-rental.git
cd car-rental
docker compose up --build
```

Tekshirish: <http://localhost:5000/health> → `{"status": "ok"}`

### Docker'siz (Python 3.12)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m app.main               # server: http://localhost:5000
pytest -v                        # testlar
flake8 app tests                 # lint
```

## API

| Metod | Yo'l | Tavsif |
|---|---|---|
| GET | `/health` | Servis holati |
| GET / POST | `/cars` | Mashinalar ro'yxati (`?status=available`) / yangi mashina |
| GET | `/cars/{id}` | Bitta mashina |
| GET / POST | `/bookings` | Bronlar / yangi bron (narx avtomatik hisoblanadi) |
| GET | `/bookings/{id}` | Bitta bron |
| POST | `/bookings/{id}/cancel` | Bronni bekor qilish (to'lanmagan bo'lsa) |
| GET / POST | `/payments` | To'lovlar / bron uchun to'lov |
| GET | `/maintenance` | Texnik xizmat yozuvlari |
| POST | `/cars/{id}/maintenance` | Mashinani texnik xizmatga qo'yish |
| POST | `/maintenance/{id}/close` | Texnik xizmatni yakunlash |

### Misol

```bash
curl -X POST localhost:5000/cars -H "Content-Type: application/json" \
  -d '{"model": "Chevrolet Cobalt", "plate": "01A123BC", "daily_price": 300000}'

curl -X POST localhost:5000/bookings -H "Content-Type: application/json" \
  -d '{"car_id": 1, "customer": "Ali Valiyev", "start_date": "2026-12-01", "end_date": "2026-12-04"}'

curl -X POST localhost:5000/payments -H "Content-Type: application/json" \
  -d '{"booking_id": 1, "amount": 900000, "method": "card"}'
```

Biznes qoidalari: bir mashina bir vaqtda ikki marta bron qilinmaydi; texnik xizmatdagi
mashina bron qilinmaydi; to'lov summasi bron summasiga teng bo'lishi kerak; to'langan bron
bekor qilinmaydi.

## CI/CD pipeline

Har bir PR va `main`ga push'da [ci.yml](.github/workflows/ci.yml) ishlaydi:

1. **Lint va testlar** — flake8 + pytest (natija artifact sifatida saqlanadi)
2. **Secret tekshiruvi** — gitleaks
3. **Docker** — image build + smoke test; `main`da `ghcr.io`ga push
4. **Deploy (CD)** — `main`da Render serveriga avtomatik deploy + health check
5. **Kubernetes** — manifestlar kubeconform bilan tekshiriladi

## 🌐 Serverga deploy (CD) — Render

Ilova bepul [Render](https://render.com) serverida ishlaydi: **https://car-rental-XXXX.onrender.com/health**
(havolani o'zingiznikiga almashtiring).

Qanday ishlaydi: `main`ga merge → CI (lint, test, gitleaks, docker) yashil → `deploy` job Render'ning
**deploy hook**'ini chaqiradi → Render yangi Docker image'ni build qilib ishga tushiradi → CI `/health`ni
tekshiradi. Deploy hook maxfiy — u kodda emas, **GitHub Secrets**da (`RENDER_DEPLOY_HOOK`) saqlanadi.

> Bepul serverda 15 daqiqa ishlatilmasa ilova "uxlaydi"; birinchi so'rov ~50 soniya kechikishi mumkin.

## Kubernetes

```bash
# minikube yoki kind klasterida
kubectl apply -f k8s/
kubectl get pods -l app=car-rental
minikube service car-rental --url     # yoki http://<node-ip>:30080
```

Image: `ghcr.io/shaxriyoraxunov/car-rental:latest` (CI `main`ga push'da avtomatik yuklaydi).

## Ish jarayoni

1. PO issue ochadi → assignee va label qo'yiladi → Project board'da "Todo"
2. Dasturchi branch ochadi: `feature/<issue-raqami>-qisqa-nom`
3. PR ochiladi (shablon to'ldiriladi), CI yashil bo'lishi shart
4. Ikkinchi a'zo PR'ni [review checklist](docs/review-checklist.md) bo'yicha ko'rib, aniq izoh qoldiradi va **Approve** beradi (majburiy)
5. Tech Lead `main`ga merge qiladi → issue avtomatik yopiladi

Batafsil: [CONTRIBUTING.md](CONTRIBUTING.md).
