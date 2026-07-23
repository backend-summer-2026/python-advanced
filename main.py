import asyncio
import time

import httpx

BASE_URL = "https://httpbin.org"

async def process_01():
    print('start 01')
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/delay/3", timeout=30)
    print('end 01')

async def process_02():
    print('start 02')
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/delay/4", timeout=30)
    print('end 02')

async def process_03():
    print('start 03')
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/delay/2", timeout=30)
    print('end 03')

async def process_04():
    print('start 04')
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/delay/5", timeout=30)
    print('end 04')


async def main():
    start_time = time.perf_counter()

    await asyncio.gather(
        process_01(),
        process_02(),
        process_03(),
        process_04()
    )

    end_time = time.perf_counter()

    print(f'total:', end_time - start_time)

if __name__ == '__main__':
    asyncio.run(main())
