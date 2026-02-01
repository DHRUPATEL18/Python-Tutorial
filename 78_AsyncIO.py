import asyncio


async def f1():
    await asyncio.sleep(5)
    print("F1 is done !!")


async def f2():
    await asyncio.sleep(4)
    print("F2 is done !!")


async def f3():
    await asyncio.sleep(3)
    print("F3 is done !!")


async def main():
    # It is run's parallely all functions
    L = await asyncio.gather(
        f1(),
        f2(),
        f3()
    )
    print(L)

    # task = asyncio.create_task(f1())  # it used to create task and give time while other function is executing..
    # # await f1()
    #
    # # f2 and f3 is executing one by one
    # await f2()
    # await f3()


asyncio.run(main())
