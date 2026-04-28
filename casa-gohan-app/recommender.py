"""AI matcher: Jaccard-style similarity between user pantry and recipe ingredients."""
from typing import Set, Dict, List
from models import Recipe, RecipeIngredient


def match_recipe(user_ids: Set[int], recipe: Recipe) -> Dict:
    """Compute match score for a single recipe.

    The score is computed on REQUIRED ingredients only:
        score = |user ∩ required| / |required|  (in 0..100)

    Optional ingredients influence a small bonus (up to +10) but never penalize.
    """
    required_ids = {ri.ingredient_id for ri in recipe.ingredienti if not ri.opzionale}
    optional_ids = {ri.ingredient_id for ri in recipe.ingredienti if ri.opzionale}

    if not required_ids:
        return {"score": 0, "missing_required": [], "missing_optional": []}

    intersect_required = required_ids & user_ids
    base = len(intersect_required) / len(required_ids)
    score = base * 100

    # Small optional bonus (max 10pt) — never above 100
    if optional_ids:
        bonus = (len(optional_ids & user_ids) / len(optional_ids)) * 10
        score = min(100, score + bonus)

    missing_required_ids = required_ids - user_ids
    missing_optional_ids = optional_ids - user_ids

    # Build missing ingredient labels
    by_id = {ri.ingredient_id: ri for ri in recipe.ingredienti}

    def serialize(iid: int):
        ri = by_id.get(iid)
        if not ri:
            return None
        return {
            "id": ri.ingredient.id,
            "nome": ri.ingredient.nome,
            "nome_jp": ri.ingredient.nome_jp,
            "quantita": ri.quantita,
        }

    missing_required = [s for iid in missing_required_ids if (s := serialize(iid))]
    missing_optional = [s for iid in missing_optional_ids if (s := serialize(iid))]

    return {
        "score": round(score),
        "missing_required": missing_required,
        "missing_optional": missing_optional,
    }


def rank_recipes(user_ids: Set[int], recipes: List[Recipe]) -> List[Dict]:
    """Return all recipes scored & sorted descending by score."""
    results = []
    for r in recipes:
        m = match_recipe(user_ids, r)
        results.append({
            "id": r.id,
            "nome_jp": r.nome_jp,
            "nome_it": r.nome_it,
            "regione": r.regione,
            "categoria": r.categoria,
            "difficolta": r.difficolta,
            "difficolta_label": r.difficolta_label(),
            "tempo_minuti": r.tempo_minuti,
            "immagine_url": r.immagine_url,
            "score": m["score"],
            "missing_required": m["missing_required"],
            "missing_optional": m["missing_optional"],
        })
    results.sort(key=lambda x: x["score"], reverse=True)
    return results


def status_label(score: int) -> str:
    if score >= 100:
        return "Puoi farla ora"
    if score >= 70:
        return "Ti manca poco"
    return "Manca qualcosa"
