import asyncio


async def parcels(n):
    for i in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield i


async def deliver(number):
    await asyncio.sleep(0.05)
    if number % 5 == 0:
        raise ValueError("посылка шипит")
    return "ОК"


async def dispatch(n, workers=2, capacity=3):
    queue = asyncio.Queue(maxsize=capacity)
    results = {}
    STOP = object()

    async def worker():
        while True:
            item = await queue.get()
            try:
                if item is STOP:
                    return
                try:
                    await deliver(item)
                    results[item] = "ОК"
                except ValueError:
                    results[item] = "ERROR"
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as tg:
        worker_tasks = [tg.create_task(worker()) for _ in range(workers)]

        async for p in parcels(n):
            await queue.put(p)

        for _ in range(workers):
            await queue.put(STOP)

    await queue.join()
    return results


async def main():
    print("Запуск сортировки 12 посылок...")
    result = await dispatch(12)

    print(f"Всего обработано: {len(result)}")
    print(f"Ошибки (шипящие): {sorted(k for k, v in result.items() if v == 'ERROR')}")
    print(f"Успешно доставлено: {list(result.values()).count('OK')}")

    print("\nПустая сортировка (0 посылок):")
    print(await dispatch(0))


if __name__ == "__main__":
    asyncio.run(main())