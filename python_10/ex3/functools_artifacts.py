import functools
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
        "modulo": operator.mod
    }
    res = ops[operation]
    return functools.reduce(res, spells)


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    fire_ench = functools.partial(base_enchantment, power=50, element="Fire")
    ice_ench = functools.partial(base_enchantment, power=50, element="Ice")
    light = functools.partial(base_enchantment, power=50, element="Lightning")
    return {
        "fire_enchant": fire_ench,
        "ice_enchant": ice_ench,
        "lightning_enchant": light
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n-1) + memoized_fibonacci(n-2)


@functools.singledispatch
def spell_dispatcher(value) -> callable:
    return "Invalid type"


@spell_dispatcher.register(int)
def _(value):
    return f"Damage spell -{value} HP !"


@spell_dispatcher.register(str)
def _(value):
    return f"Effect of {value} enchantment activated !"


@spell_dispatcher.register(list)
def _(value):
    result = []
    for s in value:
        res = spell_dispatcher(s)
        result.append(res)
    return result


def main():

    print("\nTesting spell reducer...")
    print(f"Sum: {spell_reducer([10, 20, 30, 40], "add")}")
    print(f"Product: {spell_reducer([24, 1000], "multiply")}")
    print(f"Max: {spell_reducer([10, 20, 30, 40, 12], "max")}")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")


if __name__ == "__main__":
    main()
