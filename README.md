# Recipe Tracker
An early prototype of a recipe tracking web app, with a home page, a login page and a MongoDB user model.

![Home page](docs/home.png)

## Screenshots
Login page:

![Login page](docs/login.png)

Login page on a phone:

<img src="docs/login-mobile.png" alt="Login page on a phone" width="300">

## Features
- Home page with links to log in or sign up
- Login page with email and password fields
- Bootstrap layout that also fits phone screens
- `User` model in `db.py` that can create users and look them up by id or email in MongoDB

This is an early prototype. The login form does not submit anything yet, there is no sign-up page, and the recipe features were not built.

## Built with
- Python 3.10+
- Quart
- PyMongo
- Jinja2 templates
- Bootstrap 5 (from a CDN)
- `old___main.py` is an earlier version of the server written with FastAPI

## Running it
Set your MongoDB connection string in `db.py` first (it is a placeholder: `mongodb+srv://USERNAME:PASSWORD@CLUSTER_URL/`).

```
pip install quart pymongo
python main.py
```
Then open http://localhost:8000.
