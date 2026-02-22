import asyncio
import random

async def fetch(url):
    await asyncio.sleep(random.uniform(0.5, 2))

    if random.random() < 0.2:
        raise Exception("隨機錯誤")
    print(2)

    return f"{url} 成功"

asyncio.run(fetch(2))
