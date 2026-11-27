from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return """<!doctype html>
<html lang="ru">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cloud Container App</title>
<style>
body { margin: 0; padding: 3rem 1.5rem; background: #eef4fa;
       color: #123048; font: 1.15rem system-ui, sans-serif; }
main { max-width: 42rem; margin: 4vh auto; padding: 2rem;
       background: white; border-top: .4rem solid #007a72; border-radius: .6rem; }
h1 { margin-top: 0; }
a { color: #00635d; }
</style>
<main>
<h1>Cloud Container App</h1>
<p>Учебное веб-приложение на Python и Flask.</p>
<p><a href="/health">Проверить состояние приложения</a></p>
</main>
</html>"""


@app.get("/health")
def health():
    return jsonify(status="ok")
