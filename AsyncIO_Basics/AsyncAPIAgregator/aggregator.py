import asyncio
from asyncio import Semaphore

from apis import *


async def aggregate_sequential():
    uspr = await fetch_user_profile()
    acctDet = await fetch_account_details()
    trans = await fetch_transactions()
    creditScore = await fetch_credit_score()
    rewardScore = await fetch_rewards()
    return {**uspr, **acctDet, **trans, **creditScore, **rewardScore}

async def aggregate_async():
    results = await asyncio.gather(fetch_user_profile(userName="unknown"),
                                    fetch_transactions(),
                                    fetch_rewards(),
                                    fetch_credit_score(),
                                    fetch_account_details(),
                                   return_exceptions=True)
    # return_exceptions=True
    ans = []
    for result in results:
        ans.append(result)
    return ans
async def aggregate_async_as_complete():
    tasks = [fetch_user_profile(userName=""),
                fetch_transactions(),
                fetch_rewards(),
                fetch_credit_score(),
                fetch_account_details()
             ]
    ans = []
    for result in asyncio.as_completed(fs=tasks): #if any one got failed then whole chain got fail no return exceptions
        awaitable = result
        try:
            ans.append(await awaitable)
        except ConnectionError as conErr:
            print(f"API FAILED: {awaitable}")
    return ans
async def aggregate_async_taskGroup():
    async with asyncio.TaskGroup() as tg:
        tasks = [
            tg.create_task(coro=fetch_user_profile(userName="Unknown")),
            tg.create_task(coro=fetch_transactions()),
            tg.create_task(coro=fetch_rewards()),
            tg.create_task(coro=fetch_credit_score()),
            tg.create_task(coro=fetch_account_details())
        ]
        # as we exit this taskGroup it auto matically awaits
        # usefull in cases where we want every task to get completed in single operation
    ans = []
    for task in tasks :
        try:
            ans.append(task.result())
        except ConnectionError as e:
            print(e)
    return ans
async def aggregate_with_sem(sem : Semaphore):
    async with sem:
        results = await asyncio.gather(fetch_user_profile(userName="Unknown"),
                                       fetch_transactions(),
                                       fetch_rewards(),
                                       fetch_credit_score(),
                                       fetch_account_details(),
                                       return_exceptions=True)
        ans = []
        for result in results:
            ans.append(result)
        return ans

