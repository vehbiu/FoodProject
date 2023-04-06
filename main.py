from db import User
from quart import Quart, render_template as render

app = Quart(__name__)


@app.route("/")
async def index():
    return await render("index.html")



if __name__ == "__main__":
    app.run(host="localhost", port=8000, debug=True)
