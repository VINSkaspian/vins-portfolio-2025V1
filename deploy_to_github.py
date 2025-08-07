import os
import requests
from zipfile import ZipFile

# === Налаштування ===
GITHUB_USERNAME = "VINSkaspian"
REPO_NAME = "vins-portfolio-2025V1"

ZIP_PATH = "vins_portfolio_multilang.zip"  # має бути в тій же папці
BRANCH = "main"

# === Введіть свій токен після запуску ===
token = input("👉 Введіть свій GitHub Token: ").strip()

# === Крок 1: Створення репозиторію ===
print("📁 Створюємо репозиторій на GitHub...")
headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github+json"
}
repo_data = {
    "name": REPO_NAME,
    "private": False,
    "auto_init": True
}
response = requests.post("https://api.github.com/user/repos", json=repo_data, headers=headers)
if response.status_code == 201:
    print(f"✅ Репозиторій '{REPO_NAME}' створено.")
else:
    print("❌ Помилка при створенні репозиторію:")
    print(response.json())
    exit(1)

# === Крок 2: Клонування репозиторію ===
print("⬇️ Клонуємо репозиторій локально...")
os.system(f"git clone https://github.com/{GITHUB_USERNAME}/{REPO_NAME}.git")

# === Крок 3: Розпаковка ZIP у репозиторій ===
print("📦 Розпаковуємо сайт у папку репозиторію...")
with ZipFile(ZIP_PATH, 'r') as zip_ref:
    zip_ref.extractall(REPO_NAME)

# === Крок 4: Коміт і пуш ===
print("🚀 Відправляємо файли на GitHub...")
os.chdir(REPO_NAME)
os.system("git add .")
os.system("git commit -m 'Deploy site to GitHub Pages'")
os.system("git push origin main")

# === Крок 5: Увімкнення GitHub Pages ===
print("🌍 Увімкнення GitHub Pages...")
pages_config = {
    "source": {
        "branch": BRANCH,
        "path": "/"
    }
}
r = requests.put(
    f"https://api.github.com/repos/{GITHUB_USERNAME}/{REPO_NAME}/pages",
    headers=headers,
    json=pages_config
)
if r.status_code in (201, 204):
    print("✅ GitHub Pages увімкнено.")
    print(f"🌐 Твій сайт буде доступний за адресою:")
    print(f"https://{GITHUB_USERNAME}.github.io/{REPO_NAME}/")
else:
    print("⚠️ Не вдалося увімкнути GitHub Pages:")
    print(r.text)