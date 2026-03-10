
import functools
import time


def spell_timer(func: callable) -> callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        t0 = time.time()
        res = func(*args, **kwargs)
        t_end = time.time()
        final_time = t_end - t0
        print(f"Spell completed in {final_time:.6f} seconds")
        return res
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            p = kwargs.get('power', args[-1] if args else 0)
            if p < min_power:
                return "Insufficient power for this spell"
            else:
                res = func(*args, **kwargs)
                return res
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    res = func(*args, **kwargs)
                    return res
                except Exception:
                    if attempt == max_attempts:
                        return (f"Spell casting failed after {max_attempts} "
                                "attempts")
                    print(f"Spell failed, retrying... "
                          f"({attempt}/{max_attempts})")
        return wrapper
    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        name = name.strip()
        if len(name) < 3:
            return False
        name_bis = name.replace(" ", "")
        return name_bis.isalpha()

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball():
    return "Fireball cast!"


if __name__ == "__main__":

    print("Testing spell timer...")

    print(f"Result: {fireball()}")

    print("\nTesting MageGuild...")

    print(MageGuild.validate_mage_name("mage"))
    print(MageGuild.validate_mage_name("m4ge"))
    mage = MageGuild()

    print(mage.cast_spell('Lightning', 15))
    print(mage.cast_spell('Low', 2))
