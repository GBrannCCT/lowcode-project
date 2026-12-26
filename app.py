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


@app.route("/about")
def about():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>About</title>
</head>
<body>
    <h1>What would you build if it took an evening instead of a quarter?</h1>
    <p>I would build a simple library manager for a home or community book collection. Instead of typing in every detail by hand, the owner would scan or enter a book’s ISBN, and the system would automatically pull in the title, author, cover image, genre and description from an online book database. Every book would then sit in one searchable catalogue.</p>
    <p>On top of that, I’d add filters so anyone can quickly narrow the collection by fiction or non-fiction, genre, or author. Finding a book should take seconds, not a hunt along the shelves.</p>
    <p>The final piece is lending. When someone borrows a book, they log their name, and the owner gets a notification. When it comes back, another alert confirms the return. Over time, the owner has a clear record of who has what, who had it before, and which books never came home.</p>
</body>
</html>"""
