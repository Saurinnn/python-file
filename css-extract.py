# extract_css.py
from pathlib import Path
import re

# =========================
# 設定（ここだけ）
# =========================
BASE_DIR = Path(r"D:\PGsaori\Web開発\Sanctuary")
HTML_FILE = BASE_DIR / "index.html"
CSS_FILE = BASE_DIR / "style.css"

# HTMLと同じ階層なので相対パス
CSS_LINK_PATH = "style.css"
# =========================

html = HTML_FILE.read_text(encoding="utf-8")

match = re.search(r"<style>(.*?)</style>", html, re.DOTALL)

if match:
    css = match.group(1).strip()

    CSS_FILE.write_text(css, encoding="utf-8")

    html = re.sub(
        r"<style>.*?</style>",
        f'<link rel="stylesheet" href="{CSS_LINK_PATH}">',
        html,
        flags=re.DOTALL,
    )

    HTML_FILE.write_text(html, encoding="utf-8")
    print("✅ ローカル用CSS書き出し完了")
else:
    print("⚠ <style> タグが見つかりませんでした")
