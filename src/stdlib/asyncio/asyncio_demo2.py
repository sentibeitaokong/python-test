import asyncio


async def fetch(name: str, delay: float) -> str:
    print(name, "开始")
    await asyncio.sleep(delay)  # 挂起当前任务，交还控制权
    print(name, "结束")
    return name


async def main() -> None:
    # 列表推导式：为每个字符创建一个任务，任务立即排入循环
    tasks = [asyncio.create_task(fetch(n, 1)) for n in "ABC"]
    # *tasks 解包列表，把每个任务分别作为位置参数传入
    results = await asyncio.gather(*tasks)  # 并发，按输入顺序返回
    print(results)


# 三个任务同时等待，总耗时约等于最慢的一个（约 1 秒，而不是 3 秒）
asyncio.run(main())
# 输出：
# A 开始
# B 开始
# C 开始
# A 结束
# B 结束
# C 结束
# ['A', 'B', 'C']
