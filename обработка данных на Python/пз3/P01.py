import asyncio
import time


async def brew(name, delay):
    print(f"Готовим {name}...")
    await asyncio.sleep(delay)
    print(f"{name} готов!")
    return name


async def make_order(order, concurrent=False):
    if not order:
        return []

    if not concurrent:
        results = []
        for name, delay in order:
            res = await brew(name, delay)
            results.append(res)
        return results
    else:
        tasks = []
        for name, delay in order:
            task = asyncio.create_task(brew(name, delay))
            tasks.append(task)

        results = await asyncio.gather(*tasks)
        return results

async def main():
    order = [("эспрессо", 0.3), ("чай", 0.2), ("какао", 0.4)]

    start = time.perf_counter()
    await make_order(order, concurrent=False)
    t1 = time.perf_counter() - start
    print(f"По очереди: {t1:.2f} сек")  # Будет ~0.9 сек

    print("-" * 20)
    start = time.perf_counter()
    await make_order(order, concurrent=True)
    t2 = time.perf_counter() - start
    print(f"Одновременно: {t2:.2f} сек")  # Будет ~0.4 сек


if __name__ == "__main__":
    asyncio.run(main())