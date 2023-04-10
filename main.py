from db import User
from quart import Quart, render_template as render, g, request

app = Quart(__name__)

@app.before_request
async def before_request():
    g.user = "f" + str(__import__("time").time())

@app.route("/")
async def index():
    return await render("index.html")


@app.get("/auth/login")
async def login():
    return await render("auth/login.html")

@app.post("/auth/login")
async def login_POST():
    data = await request.form


if __name__ == "__main__":
    app.run(host="localhost", port=8000, debug=True)
