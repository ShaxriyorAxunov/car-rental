#!/usr/bin/env bash
# Product Owner / Scrum Master: labellar, issue'lar va Project board yaratadi.
# Ishlatish: gh auth login  ->  bash scripts/setup-github.sh
set -euo pipefail

REPO="${REPO:-ShaxriyorAxunov/car-rental}"
ME="${ME:-ShaxriyorAxunov}"            # Tech Lead, DevOps, PO
SHERIK="${SHERIK:-$ME}"                # QA Lead, Tech Writer & Security
UCHINCHI="${UCHINCHI:-$ME}"            # DevOps / Platform Engineer

label() { gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force; }

echo "== Labellar =="
label "role:tech-lead" "5319e7" "Tech Lead ishi"
label "role:po"        "fbca04" "Product Owner / Scrum Master ishi"
label "role:qa"        "0e8a16" "QA & Code Review ishi"
label "role:devops"    "1d76db" "DevOps / Platform ishi"
label "role:security"  "b60205" "Technical Writer & Security ishi"
label "feature"        "a2eeef" "Yangi funksiya"
label "test"           "c5def5" "Testlar"
label "ci"             "0052cc" "CI/CD"
label "docs"           "0075ca" "Hujjatlar"
label "setup"          "ededed" "Boshlang'ich sozlash"
label "task"           "d4c5f9" "Vazifa"

echo "== Issue'lar (#1-#14) =="
issue() { gh issue create --repo "$REPO" --title "$1" --label "$2" --assignee "${4:-$ME}" --body "$(printf '%b' "$3")"; }

issue "Repo yaratish va main'ni himoyalash" "role:tech-lead,setup" \
"- [ ] Repo yaratish\n- [ ] O'qituvchini collaborator qilish\n- [ ] main uchun branch protection\n- [ ] CODEOWNERS"
issue "Ilova skeleti, .gitignore, README run steps" "role:devops" \
"- [ ] Flask skeleti\n- [ ] .gitignore\n- [ ] README'da ishga tushirish qadamlari" "$UCHINCHI"
issue "Cars API" "feature" "POST/GET /cars, status filtri, davlat raqami takrorlanmasin" "$UCHINCHI"
issue "Bookings API (narx va band sanalar)" "feature" "Narx = kunlar x kunlik narx; band sanalarga bron qilinmasin" "$UCHINCHI"
issue "Payments API" "feature" "To'lov summasi bron summasiga teng; ikki marta to'lov yo'q" "$UCHINCHI"
issue "Maintenance API" "feature" "Texnik xizmatdagi mashina bron qilinmaydi" "$UCHINCHI"
issue "PR shabloni va review checklist" "role:qa" "- [ ] .github/pull_request_template.md\n- [ ] docs/review-checklist.md" "$SHERIK"
issue "Avtomatik testlar" "role:qa,test" "pytest: barcha endpoint'lar va biznes qoidalari" "$SHERIK"
issue "Dockerfile va docker-compose" "role:devops" "Bitta buyruq: docker compose up --build" "$UCHINCHI"
issue "CI/CD workflow" "role:devops,ci" "lint, test, gitleaks, docker build/push, k8s validate" "$UCHINCHI"
issue "Kubernetes manifestlari" "role:devops" "Deployment (2 replika, probe'lar), Service, ConfigMap" "$UCHINCHI"
issue "Team charter, access.md, decisions.md" "role:security,docs" "Audit uchun hujjatlar" "$SHERIK"
issue "Secret scanning" "role:security" "- [ ] gitleaks CI'da\n- [ ] GitHub secret scanning + push protection yoqish\n- [ ] SECURITY.md" "$SHERIK"
issue "Issue'lar, labellar, Project board, meetings.md" "role:po" "- [ ] Labellar\n- [ ] Board\n- [ ] docs/meetings.md"

echo "== Project board =="
# Kerak bo'lsa: gh auth refresh -s project
if gh project create --owner "$ME" --title "Car Rental - Sprint 1" >/dev/null 2>&1; then
  NUM=$(gh project list --owner "$ME" --format json --jq '.projects[] | select(.title=="Car Rental - Sprint 1") | .number' | head -1)
  for i in $(seq 1 14); do
    gh project item-add "$NUM" --owner "$ME" --url "https://github.com/$REPO/issues/$i" >/dev/null
  done
  gh project link "$NUM" --owner "$ME" --repo "$REPO" >/dev/null 2>&1 || true
  echo "Board tayyor: https://github.com/users/$ME/projects/$NUM"
else
  echo "Board yaratilmadi. 'gh auth refresh -s project' qilib qayta urinib ko'ring yoki qo'lda yarating."
fi
echo "Tayyor."
