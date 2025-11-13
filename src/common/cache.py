from __future__ import annotations
from functools import lru_cache
from typing import Tuple

# Example cache — not wired to I/O heavy functions yet, but ready for extension.

@lru_cache(maxsize=128)
def cache_key(query: str, scope_tuple: Tuple) -> str:
    return f"{hash((query, scope_tuple))}"
