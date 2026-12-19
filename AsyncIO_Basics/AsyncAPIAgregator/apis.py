import asyncio


async def fetch_user_profile(userName =' '):
    print("Coroutine Invoked : fetch_user_profile")
    await asyncio.sleep(5.0)
    if userName.lower() == "unknown":
        raise ConnectionError("API TIMEDOUT")

    return {
        "name":"sid",
        "uid" : "123"
    }


async def fetch_account_details():
    print("Coroutine Invoked : fetch_account_details")
    await asyncio.sleep(1.5)
    return {
        "account_number" : "7765",
        "balance" : 12000
    }

async def fetch_transactions():
    print("Coroutine Invoked : fetch_transactions")
    await asyncio.sleep(2.5)
    return {
        "txn_id1" : "234",
        "txn_id2": "23411",
    }
async def fetch_credit_score():
    print("Coroutine Invoked : fetch_credit_score")
    await asyncio.sleep(1.5)
    return { "creditScore" : 25}

async def fetch_rewards():
    print("Coroutine Invoked : fetch_rewards")
    await asyncio.sleep(1.5)
    return {"reward":500}