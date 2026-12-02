import asyncio


async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name)
    return (name, gold)


async def collect_report(routes):
    if not routes:
        return [], []
    finished = []
    coroutines = [scout(name, delay, gold, finished) for name, delay, gold in routes]
    report = await asyncio.gather(*coroutines)
    return report, finished


async def main():
    routes = [
        ("Борис", 0.30, 40),
        ("Кот", 0.05, 7),
        ("Зоя", 0.15, 25),
    ]

    report, finished = await collect_report(routes)
    print(report)
    print("Кто вернулся первым:", finished)
    print(await collect_report([]))


if __name__ == "__main__":
    asyncio.run(main())