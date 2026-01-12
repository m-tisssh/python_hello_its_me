async def magic_func() -> int:
    return 42


async def fix_this_code() -> int:
    # Дано: С этой функцией что-то не так,
    # необходимо разобраться что именно и починить её.
    # 
    # Фикс: добавлен await перед вызовом magic_func,
    # так как нужно возвратить результат выполнения корутины,
    # а не саму корутину
    return await magic_func()
