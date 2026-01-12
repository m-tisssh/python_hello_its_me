from asyncio import Task
from typing import Callable, Coroutine, Any


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    # На вход приходит одна из стадий жизненного цикла корутины,
    # необходимо вернуть результат её выполнения.
    # функция (callable)
    if isinstance(f, Callable):
        cor = f()
        return await cor
    # корутина
    elif isinstance(f, Task):
        return await f
    # Task (create_task(foo()))
    elif isinstance(f, Coroutine):
        return await f
    else:
        raise ValueError('invalid argument')
