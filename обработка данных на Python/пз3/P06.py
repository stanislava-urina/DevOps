import asyncio
import time

def stamp_report():
    time.sleep(0.6)
    return "справка: дракон жив"

async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)

async def main():
    p_task = asyncio.create_task(pulse())
    result = await asyncio.to_thread(stamp_report)
    await p_task
    print(result)

if __name__ == "__main__":
    asyncio.run(main())