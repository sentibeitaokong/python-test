import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan():
    print("连接数据库")
    await asyncio.sleep(0.5)
    try:
        yield "连接完成"
    finally:
        await asyncio.sleep(0.5)
        print("释放连接池")


async def main():
    async with lifespan() as e:
        print("使用中", e)


if __name__ == "__main__":
    asyncio.run(main())
