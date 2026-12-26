from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Hello</title>
</head>
<body>
    <h1>Hello from Gerry</h1>
</body>
</html>"""
