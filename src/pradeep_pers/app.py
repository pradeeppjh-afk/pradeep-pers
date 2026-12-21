from flask import Flask, render_template

from pradeep_pers.profile import PROFILE


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def home() -> str:
        return render_template("index.html", profile=PROFILE)

    return app


app = create_app()
