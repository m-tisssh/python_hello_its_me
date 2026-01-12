import asyncio
from typing import Coroutine


async def limit_execution_time(coro: Coroutine, max_execution_time: float) -> None:
    # Функция принимает на вход корутину, которую необходимо запустить, однако иногда она выполняется
    # слишком долго, это время необходимо ограничить переданным на вход количеством секунд.
    #
    # Тест проверяет, что каждая переданная корутина была запущена, и все они завершились за заданное
    # время.
    loop = asyncio.get_event_loop()
    start = loop.time()

    task = asyncio.create_task(coro)

    try:
        await asyncio.wait_for(task, timeout=max_execution_time)
    except asyncio.TimeoutError:
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass

    # Ждём оставшееся время
    elapsed = loop.time() - start
    remaining = max_execution_time - elapsed
    if remaining > 0:
        await asyncio.sleep(remaining)


async def limit_execution_time_many(*coros: Coroutine, max_execution_time: float) -> None:
    # Функция эквивалентна limit_execution_time, но корутин на вход приходит несколько.
    loop = asyncio.get_event_loop()
    start = loop.time()

    tasks = [asyncio.create_task(coro) for coro in coros]

    done, pending = await asyncio.wait(tasks, timeout=max_execution_time)

    # Отменяем те, которые не успели
    for task in pending:
        task.cancel()

    if pending:
        await asyncio.gather(*pending, return_exceptions=True)

    elapsed = loop.time() - start
    remaining = max_execution_time - elapsed
    if remaining > 0:
        await asyncio.sleep(remaining)
