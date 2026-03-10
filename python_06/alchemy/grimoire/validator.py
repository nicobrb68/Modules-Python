

def validate_ingredients(ingredients: str) -> str:
    valid: list = ["fire", "water", "earth", "air"]
    words = ingredients.split()
    if all(item in valid for item in words):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
