import asyncio
from collections.abc import AsyncIterable


async def sliding_window(text: str, size: int, overlap: int) -> AsyncIterable[str]:
    if overlap >= size:
        raise ValueError("overlap必须小于size,否则窗口不会前进")
    if size <= 0:
        raise ValueError("size必须要大于0")
    step = size - overlap
    for i in range(0, len(text), step):
        await asyncio.sleep(0.5)
        yield text[i : i + size]


async def main():
    async for token in sliding_window("ABCDEFGHIJKLMNOPQRST", 10, 2):
        print(token, end="", flush=True)


asyncio.run(main())
