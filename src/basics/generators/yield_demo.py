import asyncio


async def token_stream(text: str):
    for token in text:
        await asyncio.sleep(0.1)
        yield token


async def main():
    async for token in token_stream("hello world,hello,python!"):
        # flush=False：寄快递等攒满一车（或等到换行）再发车。
        # flush=True：每来一个包裹，立刻单趟发出。
        print(token, end="", flush=True)


asyncio.run(main())
