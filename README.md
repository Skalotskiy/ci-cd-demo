# CI/CD Demo — GitHub Actions

Навчальний проєкт для демонстрації CI/CD на прикладі Python-калькулятора, автоматизованих тестів і публікації статичного сайту. Не потребує сервера, AWS або платних сервісів. Для GitHub Pages використовуйте публічний репозиторій.

## 1. Структура

```text
ci-cd-demo/
├── .github/workflows/ci-cd.yml
├── tests/test_calculator.py
├── calculator.py
├── build.py
├── requirements.txt
├── .gitignore
└── README.md
```

Pipeline: `push / pull_request → [lint + test] → build → deploy`.

| Job | Дія |
| --- | --- |
| lint | Статичний аналіз Ruff |
| test | Pytest, поріг покриття 80%, JUnit та HTML-звіт |
| build | Генерація dist/index.html та передача artifact |
| deploy | Публікація на GitHub Pages лише при push у main |

## 2. Локальний запуск

Потрібні Git і Python 3.12 (інші сумісні версії Python також можуть працювати).
Розпакуйте архів та відкрийте термінал у папці ci-cd-demo.

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Якщо PowerShell не дозволяє активацію, запускайте команди напряму через `.venv\Scripts\python.exe` замість `python`.

Спільні команди після активації:

```bash
python -m pip install -r requirements.txt
python -m ruff check .
python -m pytest -v --junitxml=reports/junit.xml --cov=calculator --cov-report=term --cov-report=html:reports/coverage --cov-fail-under=80
python build.py
python -m http.server 8000 --directory dist

--junitxml=reports/junit.xml	Генерує XML-звіт із результатами тестування.
--cov=calculator	Вимірює покриття тестами модуля calculator.py.
--cov-report=term	Виводить звіт про покриття в терміналі.
--cov-report=html:reports/coverage	Генерує інтерактивний HTML-звіт про покриття.
--cov-fail-under=80	Завершує команду з помилкою, якщо покриття менше ніж 80%.
```

Очікувано: 5 успішних тестів, 100% покриття модуля calculator, HTML-сторінка за адресою http://localhost:8000. Для зупинки сервера натисніть Ctrl+C. Звіт покриття відкрийте з `reports/coverage/index.html`.

## 3. Завантаження в GitHub

1. Створіть на https://github.com/new порожній публічний репозиторій `ci-cd-demo`. Не додавайте README, ліцензію або .gitignore під час створення — вони можуть спричинити конфлікт з локальною історією.
2. У терміналі відкрийте розпаковану папку (не папку над нею). Виконайте:

```bash
git init -b main
git add .
git commit -m "Add CI/CD demo project"
git remote add origin https://github.com/USERNAME/ci-cd-demo.git
```

Замініть USERNAME на свій GitHub username. За потреби налаштуйте Git user.name та user.email і авторизацію GitHub.

3. У GitHub відкрийте Settings → Pages → Build and deployment → Source → GitHub Actions, якщо це налаштування доступне для порожнього репозиторію.
4. Завантажте код:

```bash
git push -u origin main
```

5. Якщо Pages не вдалося налаштувати до першого push, зробіть це тепер. Якщо перший deploy не пройшов, відкрийте Actions → відповідний запуск → Re-run failed jobs (або створіть новий commit у main).
6. Вкладка Actions → CI/CD Pipeline → останній запуск. Відкрийте кожен job та його steps.
7. Після успішного deploy сайт буде доступний за адресою, яку показує job Deploy to Production або Settings → Pages. Типова адреса: https://USERNAME.github.io/ci-cd-demo/.

Важливо: GitHub Pages публікує статичні файли, а не запускає Python-сервер. Python виконується на runner лише на етапі збірки.

## 4. Сценарії демонстрації на лекції

### А. Успішний pipeline

Покажіть паралельні lint і test, залежність needs, послідовні steps, окремі runner, логи та Artifacts. Завантажте test-reports, розпакуйте його, відкрийте coverage/index.html. Cache прискорює повторні встановлення залежностей, але не замінює pip install.

### Б. Помилка тестування

У calculator.py тимчасово змініть `return a + b` на `return a - b` у функції add. Виконайте:

```bash
git add calculator.py
git commit -m "Introduce a bug in add"
git push
```

Очікувано: lint успішний, один тест не пройшов, build і deploy пропущено. Звіт тестування збережено, попередня версія сайту залишається доступною. Виправте функцію на `return a + b`, створіть новий commit і push.

### В. Помилка статичного аналізу

Тимчасово додайте `import os` на початок calculator.py, не використовуючи його. Ruff має виявити F401. Тести можуть залишатися успішними, проте build і deploy будуть заблоковані. Видаліть імпорт та зробіть новий commit.

### Г. Quality Gate

Тимчасово видаліть або закоментуйте тести множення, ділення та ділення на нуль. Залиште використані імпорти `add` і `subtract`, а невикористані імпорти видаліть, щоб lint не впав. Наявні тести успішні, але покриття calculator нижче 80%, тому test job поверне помилку. Відновіть тести й імпорти.

### Д. Автоматичне оновлення сайту та Pull Request

```bash
git switch -c feature/version-2
```

У build.py змініть `VERSION = "1.0"` на `VERSION = "2.0"`, потім:

```bash
git add build.py
git commit -m "Update calculator version to 2.0"
git push -u origin feature/version-2
```

Створіть Pull Request до main. Lint, test і build запускаються; deploy пропускається. Після merge у main запускається новий workflow із deploy. Перевірте версію на сайті.

За бажанням налаштуйте Settings → Branches → branch protection rule для main: Require a pull request before merging; Require status checks to pass before merging. Оберіть Static Code Analysis, Automated Tests, Build Application після їх першого запуску. Зверніть увагу: після цього прямий push у main може бути заборонено — сценарії помилок виконуйте через feature-гілки та PR.

## 5. Trigger

| Подія | Lint / Test / Build | Deploy |
| --- | --- | --- |
| push у main | Так | Так, якщо CI успішний |
| pull_request до main | Так | Ні |
| workflow_dispatch (Run workflow) | Так | Ні |
| push у feature без PR | Ні | Ні |

Build виконується тільки після успішних lint і test. Ручний запуск не публікує сайт за умовою deploy. Re-run запуску, створеного push у main, зберігає його початкову подію.

## 6. Необов'язкова демонстрація Secrets

У Settings → Secrets and variables → Actions створіть DEMO_API_KEY зі значенням `demo-token-12345` (навчальне значення). До steps job lint додайте:

```yaml
      - name: Check secret availability
        if: github.event_name != 'pull_request'
        env:
          API_KEY: ${{ secrets.DEMO_API_KEY }}
        run: |
          if [ -z "$API_KEY" ]; then
            echo "Secret is missing"
            exit 1
          fi
          echo "Secret is configured"
```

Не виводьте значення секретів у логах. Цей крок не включено до основного workflow, щоб перший запуск не потребував секретів.

## 7. Документація

- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
- https://docs.pytest.org/
- https://docs.astral.sh/ruff/

Залежності навмисно не зафіксовано для простоти навчального прикладу. У production варто використовувати lock-файли та фіксувати версії actions, зокрема SHA для критичних workflow.
