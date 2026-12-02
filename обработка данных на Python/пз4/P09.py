import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)
    gate = {"open": True}
    log.append("open")

    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")


async def visitor(log, ready):
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
        ready.set()
        await asyncio.Event().wait()


async def main():
    log = []

    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")

    assert not gate["open"]
    assert log == ["open", "work", "close"]


    log = []

    try:
        async with portal(log) as gate:
            raise ValueError("Ошибка")
    except ValueError:
        pass

    assert not gate["open"]
    assert log == ["open", "close"]


    log = []
    ready = asyncio.Event()

    task = asyncio.create_task(visitor(log, ready))

    await ready.wait()
    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass

    assert log == ["open", "work", "close"]
    assert task.cancelled()

    print("Все проверки пройдены")


asyncio.run(main())