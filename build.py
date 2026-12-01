"""Збірка статичної сторінки для GitHub Pages."""

from pathlib import Path

from calculator import add, divide, multiply, subtract

VERSION = "1.0"


def build():
    html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CI/CD Demo</title>
    <style>
        * {{ box-sizing: border-box; }}
        body {{ font-family: system-ui, sans-serif; background: #f1f5f9;
                color: #172033; padding: 36px 16px; margin: 0; }}
        main {{ max-width: 640px; margin: auto; background: white;
                padding: 32px; border-radius: 16px; }}
        h1 {{ color: #2563eb; margin-top: 0; }}
        .tag {{ color: #166534; background: #dcfce7; padding: 8px 12px;
                border-radius: 8px; display: inline-block; }}
        .result {{ background: #f8fafc; padding: 12px 16px;
                   border-radius: 8px; margin: 8px 0; font-size: 20px; }}
        footer {{ color: #475569; margin-top: 24px; font-size: 14px; }}
    </style>
</head>
<body>
    <main>
        <p class="tag">Навчальний проєкт · GitHub Actions</p>
        <h1>CI/CD Demo</h1>
        <h2>Calculator v{VERSION}</h2>
        <p>Результати арифметичних операцій, обчислені під час збірки.</p>
        <div class="result">2 + 3 = {add(2, 3)}</div>
        <div class="result">10 − 4 = {subtract(10, 4)}</div>
        <div class="result">3 × 4 = {multiply(3, 4)}</div>
        <div class="result">10 / 2 = {divide(10, 2):g}</div>
        <footer>Python · Pytest · Ruff · GitHub Pages</footer>
    </main>
</body>
</html>
"""
    output = Path(__file__).resolve().parent / "dist"
    output.mkdir(exist_ok=True)
    (output / "index.html").write_text(html, encoding="utf-8")
    print("Build completed: dist/index.html")


if __name__ == "__main__":
    build()
