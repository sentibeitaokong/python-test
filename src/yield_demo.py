# import asyncio
# async def token_stream(text: str):
#     for token in text:
#         await asyncio.sleep(0.1)
#         yield token
#
# async def main():
#     async for token in token_stream('hello world,hello,python!'):
#         # flush=False：寄快递等攒满一车（或等到换行）再发车。
#         # flush=True：每来一个包裹，立刻单趟发出。
#         print(token,end="",flush=True)
#
# asyncio.run(main())

import asyncio
from collections.abc import AsyncIterable

async def sliding_window(text: str, size: int, overlap: int)->AsyncIterable[str]:
    if overlap >= size:
        raise ValueError('overlap必须小于size,否则窗口不会前进')
    if size <= 0:
        raise ValueError('size必须要大于0')
    step=size-overlap
    for i in range(0,len(text),step):
        await asyncio.sleep(0.5)
        yield text[i:i+size]

async def main():
    async for token in sliding_window('ABCDEFGHIJKLMNOPQRST',10,2):
        print(token,end='',flush=True)

asyncio.run(main())



