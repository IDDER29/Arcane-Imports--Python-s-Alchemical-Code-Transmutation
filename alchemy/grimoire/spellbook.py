def record_spell(spell_name: str, ingredients: str) -> str:
    # Late import technique: importing inside the function
    # avoids circular dependency if validator ever needs spellbook
    from .validator import validate_ingredients

    validation_result = validate_ingredients(ingredients)

    if "VALID" in validation_result and "INVALID" not in validation_result:
        return f"Spell recorded: {spell_name} ({validation_result})"
    else:
        return f"Spell rejected: {spell_name} ({validation_result})"
