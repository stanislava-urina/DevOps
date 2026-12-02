import asyncio


async def prepare(name, delay, fail, started, cleaned):
    started.append(name)

    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name} провалил подготовку!")
        return name
    finally:
        cleaned.append(name)


async def main():
    members = [
        ("маг", 0.4, False),
        ("танк", 0.1, True),
        ("лекарь", 0.6, False)
    ]

    started = []
    cleaned = []

    try:
        async with asyncio.TaskGroup() as tg:
            for name, delay, fail in members:
                tg.create_task(prepare(name, delay, fail, started, cleaned))
    except* RuntimeError as eg:
        for error in eg.exceptions:
            print(f"Ошибка в рейде: {error}")

    print("Кто начал подготовку:", started)
    print("За кем убрали (кто закончил):", cleaned)


if __name__ == "__main__":
    asyncio.run(main())