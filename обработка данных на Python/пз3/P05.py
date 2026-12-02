import asyncio

scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
}


async def request(name, attempt):
    await asyncio.sleep(0.03)

    answers = scenarios[name]
    if attempt > len(answers):
        answer = answers[-1]
    else:
        answer = answers[attempt - 1]

    if answer == "ok":
        return "добыча: " + name
    elif answer == "temporary":
        raise ConnectionError("Временная ошибка")
    elif answer == "forbidden":
        raise PermissionError("Нет доступа")


async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError("Попыток должно быть >= 1")

    log = []

    for i in range(1, attempts + 1):
        log.append(i)
        try:
            return await request(name, i)
        except ConnectionError:
            if i == attempts:
                raise
            wait_time = base_delay * (2 ** (i - 1))
            await asyncio.sleep(wait_time)
        except (PermissionError, asyncio.CancelledError):
            raise


async def main():
    print(await retry("сундук"))

    try:
        await retry("замок")
    except PermissionError:
        print("Замок: нет доступа")

    try:
        await retry("мост")
    except ConnectionError:
        print("Мост: связь не восстановлена")


if __name__ == "__main__":
    asyncio.run(main())