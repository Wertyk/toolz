from __future__ import annotations

from typing import Callable, Tuple, Type, Union


def raises(
    err: Union[Type[BaseException], Tuple[Type[BaseException], ...]],
    lamda: Callable[[], object],
) -> bool:
    try:
        lamda()
        return False
    except err:
        return True


no_default = '__no__default__'
