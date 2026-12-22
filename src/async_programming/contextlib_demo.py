# import time
# class TimeBlock:
#     def __init__(self,label:str='耗时')->None:
#         self.label=label
#         self.startTime:float=0.0
#         self.elapsed:float=0.0
#     def __enter__(self):
#         self.startTime=time.perf_counter()
#         return self
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         self.elapsed=time.perf_counter()-self.startTime
#         status='异常中断' if exc_type is not None else '完成'
#         print(f'{self.label} {status},耗时 {self.elapsed*1000:.3f}ms')
#         return False
# try:
#     with TimeBlock('异常任务耗时'):
#         time.sleep(0.5)
#         raise ValueError('数据库连接失败')
# except ValueError as e:
#     print('成功捕获异常',e)
import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan():
    print('连接数据库')
    await asyncio.sleep(0.5)
    try:
        yield '连接完成'
    finally:
        await asyncio.sleep(0.5)
        print('释放连接池')
async def main():
    async with lifespan() as e:
        print('使用中',e)

if __name__=='__main__':
    asyncio.run(main())

