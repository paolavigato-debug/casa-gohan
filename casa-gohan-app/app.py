"""Casa Gohan — Flask web app entry point."""
import json
import os

from flask import (
    Flask, render_template, request, jsonify, abort, url_for, redirect
)

from models import db, Recipe, Ingredient, Shop, RecipeIngredient
from recommender import rank_recipes, status_label


def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    base_dir = os.path.abspath(os.path.dirname(__file__))
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"sqlite:///{os.path.join(base_dir, 'casa_gohan.db')}"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JSON_AS_ASCII"] = False
    db.init_app(app)

    # ------------------------------------------------------------------ pages
    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/ricette")
    def ricette():
        recipes = Recipe.query.order_by(Recipe.nome_it.asc()).all()
        regioni = sorted({r.regione for r in recipes})
        categorie = sorted({r.categoria for r in recipes})
        return render_template(
            "ricette.html",
            recipes=recipes,
            regioni=regioni,
            categorie=categorie,
        )

    @app.route("/ricetta/<int:recipe_id>")
    def ricetta_detail(recipe_id: int):
        r = Recipe.query.get_or_404(recipe_id)
        try:
            steps = json.loads(r.procedimento)
        except Exception:
            steps = [r.procedimento]
        return render_template(
            "ricetta_detail.html",
            recipe=r,
            steps=steps,
        )

    @app.route("/cosa-cucino")
    def cosa_cucino():
        ingredients = Ingredient.query.order_by(Ingredient.categoria, Ingredient.nome).all()
        # Group for the UI
        gruppi = {}
        for ing in ingredients:
            gruppi.setdefault(ing.categoria, []).append(ing)
        return render_template("cosa_cucino.html", gruppi=gruppi)

    @app.route("/mappa")
    def mappa():
        shops = Shop.query.order_by(Shop.nome.asc()).all()
        return render_template("mappa.html", shops=shops)

    @app.route("/glossario")
    def glossario():
        ingredients = Ingredient.query.order_by(Ingredient.nome).all()
        categorie = sorted({i.categoria for i in ingredients})
        return render_template(
            "glossario.html",
            ingredients=ingredients,
            categorie=categorie,
        )

    # ------------------------------------------------------------------ APIs
    @app.route("/api/ingredients")
    def api_ingredients():
        ings = Ingredient.query.order_by(Ingredient.categoria, Ingredient.nome).all()
        return jsonify([
            {
                "id": i.id,
                "nome": i.nome,
                "nome_jp": i.nome_jp,
                "categoria": i.categoria,
                "descrizione": i.descrizione,
                "immagine_url": i.immagine_url,
                "dove_comprarlo": i.dove_comprarlo,
            }
            for i in ings
        ])

    @app.route("/api/shops")
    def api_shops():
        shops = Shop.query.order_by(Shop.nome).all()
        return jsonify([
            {
                "id": s.id,
                "nome": s.nome,
                "indirizzo": s.indirizzo,
                "tipo": s.tipo,
                "lat": s.latitudine,
                "lng": s.longitudine,
                "sito_web": s.sito_web,
                "specialita": s.specialita,
            }
            for s in shops
        ])

    @app.route("/api/match", methods=["POST"])
    def api_match():
        payload = request.get_json(silent=True) or {}
        ids = payload.get("ingredient_ids") or []
        try:
            user_ids = {int(x) for x in ids}
        except (TypeError, ValueError):
            return jsonify({"error": "ingredient_ids deve essere una lista di interi"}), 400

        recipes = Recipe.query.all()
        ranked = rank_recipes(user_ids, recipes)
        for r in ranked:
            r["status_label"] = status_label(r["score"])
            r["url"] = url_for("ricetta_detail", recipe_id=r["id"])
        return jsonify({"results": ranked, "count": len(ranked)})

    # ------------------------------------------------------------------ errors
    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    # ------------------------------------------------------------------ context
    @app.context_processor
    def inject_globals():
        return {
            "BRAND_NAME": "Casa Gohan",
            "BRAND_TAGLINE": "Japanese Emotions",
        }

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
