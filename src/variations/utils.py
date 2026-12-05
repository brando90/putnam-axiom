import re
import random
import string
import inspect
from typing import Callable, Dict, List, Union

import numpy as np

PUTNAM_VARIATIONS = {}

def replace_map(string: str, map: dict[str, str]) -> str:
    """
    Replaces all instances of the keys in the map with the corresponding values.
    :param string: The string to replace characters in.
    :param map: A dictionary mapping characters to their replacements.
    :return: The string with all replacements made.
    """
    for key, value in map.items():
        string = string.replace(key, str(value))
    return string


MAX_RETRIES = 200
_SYMBOL = re.compile(r"(?<![A-Za-z\\])[A-Za-z](?![A-Za-z])")


def _flat(v):
    return tuple(v) if isinstance(v, (list, tuple, set)) else (() if v is None else (v,))


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def used_symbols(text: str) -> set:
    """Every standalone single letter in `text` (LaTeX command letters excluded). Conservative: also catches the article 'a'."""
    return set(_SYMBOL.findall(text))


def sample_variation(func):
    """Return `sample(rng, **fixed)` for a @variation function.

    Root-cause fix (12-05-2026): (1) letters are drawn excluding every single-letter symbol of the ORIGINAL problem and solution
    (so the original letter can never come back and a new letter cannot collide with a fixed symbol, e.g. 1951_14's r);
    (2) the rendered problem is compared with the original and re-drawn up to MAX_RETRIES times, then a RuntimeError is raised,
    so a copy of the original is never emitted; (3) all randomness comes from the explicit `rng` (random.Random)."""
    assert hasattr(func, 'generators'), f'Function {func} does not have generators attribute'

    def wrapper(rng=None, original=None, **kwargs) -> Dict:
        if rng is None:
            raise ValueError(f'{func.__name__}: pass rng=random.Random(seed); global random state is not used')
        assert func.generators is not None, (f'Function {func} does not have generators attribute. Did you '
                                             f'forget to set the generators parameter in the @variation decorator?')
        refs = _reference_texts(func, original)
        exclude = set().union(*(used_symbols(r['problem'] + ' ' + r['solution']) for r in refs))
        for _attempt in range(MAX_RETRIES):
            sampled_params = dict(kwargs)
            for param in func.generators:
                if param not in kwargs:
                    sampled_params[param] = func.generators[param].sample(sampled_params=sampled_params, rng=rng, exclude=exclude,
                                                                          avoid=_flat(func.original_params.get(param)))
            assert set(sampled_params) == set(func.original_params), (
                f'Generated params do not match original params: {list(sampled_params)} vs {list(func.original_params)}')
            try:
                sample = func(**sampled_params)
            except (AssertionError, ValueError):  # e.g. 1955_1 asserts two drawn primes differ: re-draw, do not abort
                continue
            if all(_norm(sample['problem']) != _norm(r['problem']) for r in refs):
                return {'problem': sample['problem'], 'solution': sample['solution'], 'type': sample['type'], 'params': sampled_params,
                        'rename_only': all(type(g).__name__ == 'RandomVariable' for g in func.generators.values())}
        raise RuntimeError(f'{func.__name__}: every one of {MAX_RETRIES} draws reproduced the original problem text')
    return wrapper


def _reference_texts(func, original):
    """The original problem/solution to exclude symbols from and compare against: the published record (`original`, a dict with
    problem/solution) and the function rendered at its original_params, when that renders. At least one is required."""
    refs = [original] if original else []
    try:
        refs.append(func(**func.original_params))
    except Exception:  # some functions take list-valued params (RandomPrime) and cannot render original_params as declared
        pass
    if not refs:
        raise RuntimeError(f'{func.__name__}: original text unavailable (pass original=record); refusing to sample unchecked')
    return refs


def variation(year: str, id: str,
            #   generators: dict | Callable = None,
            generators: Union[Dict, Callable] = None,
              original_params: dict = None):
    """
    Decorator that takes in a function that generates a problem variation and adds it to the variations dictionary
    with the year and id as the key.
    :param year: The year of the Putnam exam.
    :param id: The id of the problem.
    :param generators: Dictionary of parameter generators or a callable that generates the parameters.
    :param original_params: The original parameters of the problem.
    """

    def decorator(func):
        if year not in PUTNAM_VARIATIONS:
            PUTNAM_VARIATIONS[year] = {}
        if id in PUTNAM_VARIATIONS[year]:
            raise ValueError(f'Variation for year {year} and id {id} already exists.')

        func.original_params = original_params
        if callable(generators):
            raise TypeError(f'{year}_{id}: callable generators are not allowed; use a dict of generators.Generator objects '
                            f'(only that path enforces symbol exclusion, the != original check and seeded rng)')
        else:
            func.generators = generators
            func.sample = sample_variation(func)

        # assert that the function params match the given original_params
        func_params = set(inspect.signature(func).parameters.keys())
        assert func_params == set(original_params.keys()), \
            f'Function {func.__name__} signature {func_params} does not match original parameters {set(original_params.keys())}'

        PUTNAM_VARIATIONS[year][id] = func
        return func

    return decorator


def single_char_variable(excluded_chars: str, case: str = 'both_lower_and_upper_cases', *, rng: random.Random = None) -> str:
    """
    excluded_chars := "Characters that the user specified not to choose"
    ref: https://chat.openai.com/c/31a6b2ce-b9ec-40bd-aad3-c3527aab05b4
    """
    assert excluded_chars != ''
    if rng is None:
        raise ValueError('single_char_variable: pass rng=random.Random(seed); the global random module is not used')
    if case == 'lower':
        characters = string.ascii_lowercase
    elif case == 'upper':
        characters = string.ascii_uppercase
    else:
        characters = string.ascii_letters
    # Create a list of characters to choose from, excluding the specified ones
    allowed_chars = [char for char in characters if char not in excluded_chars]

    # Choose a random character from the allowed list
    random_char = rng.choice(allowed_chars)

    # Convert the random character to a string (it is already a string, but for clarity)
    random_char_str = str(random_char)
    return random_char_str


def assert_dicts_different(dict1: dict, dict2: dict):
    """Recursively asserts that two dictionaries are different."""
    assert isinstance(dict1, dict), "First argument must be a dictionary"
    assert isinstance(dict2, dict), "Second argument must be a dictionary"

    if dict1 == dict2:
        raise AssertionError("Dictionaries are equal")

    for key in dict1:
        if key not in dict2:
            continue
        
        value1 = dict1[key]
        value2 = dict2[key]

        if isinstance(value1, dict) and isinstance(value2, dict):
            assert_dicts_different(value1, value2)
        else:
            print(f'key: {key}, value1: {value1}, value2: {value2}')
            assert value1 != value2, f"Values for key '{key}' are equal"

# -- Tests

def single_char_variable_test_():
    # Characters that the user specified not to choose
    for i in range(10):
        excluded_chars = "aeiou"  # Example: Excluding vowels
        rand_char = single_char_variable(excluded_chars, rng=random.Random(i))
        excluded_chars += rand_char
        print(rand_char)


if __name__ == '__main__':
    single_char_variable_test_()
    print(f'Done!\a')
