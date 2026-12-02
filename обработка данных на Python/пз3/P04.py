import asyncio

async def probe(name, delay, mode):
    await asyncio.sleep(delay)
    if mode == "ok":
        return "pong"
    else:
        raise ConnectionError("Сломалось")

async def check_one(service, timeout=0.2):
    name, delay, mode = service
    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)
        return (name, "OK")
    except TimeoutError:
        return (name, "TIMEOUT")
    except ConnectionError:
        return (name, "ERROR")

async def audit(services, timeout=0.2):
    tasks = [check_one(s, timeout) for s in services]
    return await asyncio.gather(*tasks)


async def main():
    services = [
        ("сайт", 0.05, "ok"),
        ("оракул", 1.00, "ok"),
        ("почта", 0.03, "error"),
    ]

    result = await audit(services, timeout=0.2)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())