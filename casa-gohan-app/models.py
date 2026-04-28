"""SQLAlchemy models for Casa Gohan."""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Recipe(db.Model):
    __tablename__ = "recipes"
    id = db.Column(db.Integer, primary_key=True)
    nome_jp = db.Column(db.String(120), nullable=False)
    nome_it = db.Column(db.String(180), nullable=False)
    regione = db.Column(db.String(80), nullable=False)
    categoria = db.Column(db.String(60), nullable=False)
    difficolta = db.Column(db.Integer, nullable=False)  # 1=facile, 2=media, 3=avanzata
    tempo_minuti = db.Column(db.Integer, nullable=False)
    porzioni = db.Column(db.Integer, nullable=False, default=2)
    nota_storica = db.Column(db.Text, nullable=False)
    procedimento = db.Column(db.Text, nullable=False)  # JSON list of steps
    youtube_url = db.Column(db.String(255))
    immagine_url = db.Column(db.String(500))

    ingredienti = db.relationship(
        "RecipeIngredient",
        backref="recipe",
        cascade="all, delete-orphan",
        lazy="select",
    )

    def difficolta_label(self):
        return {1: "Facile", 2: "Media", 3: "Avanzata"}.get(self.difficolta, "Media")


class Ingredient(db.Model):
    __tablename__ = "ingredients"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    nome_jp = db.Column(db.String(120))
    categoria = db.Column(db.String(80), nullable=False)
    descrizione = db.Column(db.Text, nullable=False)
    immagine_url = db.Column(db.String(500))
    dove_comprarlo = db.Column(db.String(255))


class Shop(db.Model):
    __tablename__ = "shops"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    indirizzo = db.Column(db.String(255), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)  # fisico | online | entrambi
    latitudine = db.Column(db.Float, nullable=False)
    longitudine = db.Column(db.Float, nullable=False)
    sito_web = db.Column(db.String(255))
    specialita = db.Column(db.String(255))


class RecipeIngredient(db.Model):
    __tablename__ = "recipe_ingredients"
    id = db.Column(db.Integer, primary_key=True)
    recipe_id = db.Column(db.Integer, db.ForeignKey("recipes.id"), nullable=False)
    ingredient_id = db.Column(db.Integer, db.ForeignKey("ingredients.id"), nullable=False)
    quantita = db.Column(db.String(60), nullable=False, default="q.b.")
    opzionale = db.Column(db.Boolean, default=False)

    ingredient = db.relationship("Ingredient")
