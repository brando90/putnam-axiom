"""Parameter generators for Putnam-AXIOM functional variations.

Root-cause fix (12-05-2026, docs/lessons/variation_near_copies.md): every generator draws from an explicit `random.Random`
instance (`rng`) and from sorted pools, so output is a pure function of the seed (no dependence on PYTHONHASHSEED / set order).
`RandomVariable` never returns a letter listed in `exclude` (the caller passes every single-letter symbol of the original
problem and solution, which includes the original letter itself) nor a letter already drawn for another parameter.
"""
import math
import random
import string


def _rng(rng):
    if rng is None:
        raise ValueError("pass an explicit random.Random instance (rng=...); the global random module is not used")
    return rng


class Generator:
    def sample(self, sampled_params=None, rng=None, exclude=()):
        """Draw one value. sampled_params: already-drawn params; rng: random.Random; exclude: values that must not be returned."""
        raise NotImplementedError


class Literal(Generator):
    def __init__(self, value):
        self.value = value

    def sample(self, sampled_params=None, rng=None, exclude=()):
        return self.value


class RandomInt(Generator):
    def __init__(self, min, max):
        self.min = min
        self.max = max

    def sample(self, sampled_params=None, rng=None, exclude=()):
        return _rng(rng).randint(self.min, self.max)


class RandomFloat(Generator):
    def __init__(self, min, max):
        self.min = min
        self.max = max

    def sample(self, sampled_params=None, rng=None, exclude=()):
        return _rng(rng).uniform(self.min, self.max)


class RandomPrime(Generator):
    def __init__(self, min, max, n=1):
        self.min = min
        self.max = max
        self.n = n

    @staticmethod
    def is_prime(n):
        if n <= 1 or (n % 2 == 0 and n > 2):
            return False
        return all(n % i for i in range(3, int(math.sqrt(n)) + 1, 2))

    def _sample(self, rng):
        primes = [p for p in range(self.min, self.max + 1) if self.is_prime(p)]
        if not primes:
            raise ValueError(f"no prime in [{self.min}, {self.max}]")
        return rng.choice(primes)

    def sample(self, sampled_params=None, rng=None, exclude=()):
        rng = _rng(rng)
        return [self._sample(rng) for _ in range(self.n)]


class RandomVariable(Generator):
    def __init__(self, available_values='both'):
        if available_values == 'lower':
            characters = string.ascii_lowercase
        elif available_values == 'upper':
            characters = string.ascii_uppercase
        else:
            characters = string.ascii_letters
        self.characters = characters

    def sample(self, sampled_params=None, rng=None, exclude=()):
        taken = set(exclude) | {v for v in (sampled_params or {}).values() if isinstance(v, str)}
        pool = sorted(c for c in self.characters if c not in taken)
        if not pool:
            raise ValueError(f"RandomVariable: no letter left in {self.characters!r} after excluding {sorted(taken)}")
        return _rng(rng).choice(pool)
