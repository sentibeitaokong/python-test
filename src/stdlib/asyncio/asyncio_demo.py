import asyncio
import time


async def slow_job(taskid: int) -> str:
    await asyncio.sleep(0.5)
    return f"任务{taskid}->完成"


async def run_limit(sem: asyncio.Semaphore, taskid: int) -> str:
    async with sem:
        return await asyncio.wait_for(slow_job(taskid), timeout=1)


async def main() -> None:
    start = time.perf_counter()
    sem = asyncio.Semaphore(3)
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(run_limit(sem, i)) for i in range(10)]
    print(f"总耗时{time.perf_counter() - start:.3f}s")
    print([t.result() for t in tasks])


if __name__ == "__main__":
    asyncio.run(main())
