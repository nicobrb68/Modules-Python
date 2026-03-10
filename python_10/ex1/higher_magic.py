

def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combined(*args):
        return (spell1(*args), spell2(*args))
    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplified(*args):
        return (base_spell(*args) * multiplier)
    return amplified


def conditional_caster(condition: callable, spell: callable) -> callable:
    def is_true(*args):
        if condition(*args):
            return spell(*args)
        else:
            return ("Spell fizzled")
    return is_true


def spell_sequence(spells: list[callable]) -> callable:
    def cast_list(*args):
        result = []
        for s in spells:
            res = s(*args)
            result.append(res)
        return result
    return cast_list


def spell_hit(target) -> str:
    return f"Fireball hits {target}"


def spell_heal(target) -> str:
    return f"Heals {target}"


def spell_power(target) -> str:
    return 10


def main() -> None:
    print("Testing spell combiner...")
    target = "Dragon"
    res = spell_combiner(spell_hit, spell_heal)
    print(f"Combined spell result: {res(target)}\n")

    print("Testing power amplifier...")
    mult = power_amplifier(spell_power, 3)
    print(f"Original: {spell_power(target)}, Amplified: {mult(target)}")


if __name__ == "__main__":
    main()
