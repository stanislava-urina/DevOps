import asyncio

passengers = ["Гоблин-" + str(i) for i in range(1, 9)]


async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("Лимит должен быть >= 1")
    if not passengers:
        return [], 0

    sem = asyncio.Semaphore(limit)
    active = 0
    peak = 0
    arrived = []

    async def teleport_one(name):
        nonlocal active, peak
        async with sem:
            active += 1
            if active > peak:
                peak = active
            try:
                await asyncio.sleep(0.1)
                arrived.append(name)
            finally:
                active -= 1

    tasks = [asyncio.create_task(teleport_one(p)) for p in passengers]
    await asyncio.gather(*tasks)
    return arrived, peak


async def main():
    arrived, peak = await teleport_all(passengers, limit=3)
    assert arrived == passengers
    assert 1 < peak <= 3
    print("OK:", arrived, "peak =", peak)

    assert await teleport_all(["Шаман"], limit=1) == (["Шаман"], 1)
    assert await teleport_all([], limit=3) == ([], 0)


asyncio.run(main())