import asyncio

import httpx


async def fetch_all(urls: list[str], max_concurrency: int = 3) -> list[str | None]:
    sem = asyncio.Semaphore(max_concurrency)
    async with httpx.AsyncClient(timeout=5.0) as client:

        async def fetch_one(url: str) -> int | None:
            async with sem:
                try:
                    resp = await client.get(url)
                    resp.raise_for_status()
                    return resp.status_code
                except httpx.TimeoutException as exc:
                    print(f"请求超时：{exc}")
                    return None
                except httpx.HTTPStatusError as exc:
                    return exc.response.status_code

        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(fetch_one(u)) for u in urls]
    return [t.result() for t in tasks]


if __name__ == "__main__":
    target_urls = [
        "https://github.com/sentibeitaokong/python-enterprise-demo",
        "https://github.com/sentibeitaokong/Python-Docs",
        "https://github.com/sentibeitaokong/python-test1",
    ]
    results = asyncio.run(fetch_all(target_urls))
    print(results)
