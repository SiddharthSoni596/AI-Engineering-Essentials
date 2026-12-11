# Project 1: Async API Aggregator

**Tech:** Python, asyncio  
**Level:** Beginner

## 1. Problem Statement

Build a banking dashboard backend that fetches data from five independent APIs concurrently and combines their responses.

## 2. APIs to Implement

Create five async functions using `asyncio.sleep()` to simulate API latency.

1. `fetch_user_profile()`
2. `fetch_account_details()`
3. `fetch_transactions()`
4. `fetch_credit_score()`
5. `fetch_rewards()`

Each API should return mock dictionary data and have a different response time.

## 3. Functional Requirements

- [ ] Implement sequential API execution.
- [ ] Implement concurrent execution using `asyncio.gather()`.
- [ ] Compare sequential vs concurrent execution time.
- [ ] Schedule tasks using `asyncio.create_task()`.
- [ ] Understand task states using `done()` and `result()`.
- [ ] Introduce random API failures and handle them independently.
- [ ] Implement API timeouts using `asyncio.wait_for()`.
- [ ] Process results using `asyncio.as_completed()`.
- [ ] Limit concurrent calls using `asyncio.Semaphore`.
- [ ] Demonstrate task cancellation.

## 4. Expected Output

A consolidated response containing successful API results and errors for failed APIs.

```python
{
    "user_profile": {"name": "Alex"},
    "account_details": {"balance": 50000},
    "transactions": {"count": 10},
    "credit_score": None,
    "rewards": {"points": 1200},
    "errors": {
        "credit_score": "API timeout"
    }
}
```

## 5. Project Structure

```text
async-api-aggregator/
├── README.md
├── main.py
├── apis.py
├── aggregator.py
└── utils.py
```

Start with a single file if easier.

## 6. Learning Goals

Understand:
- Coroutines vs Tasks
- `await` and event loop
- `create_task()` and `gather()`
- `as_completed()`
- Exception handling and timeouts
- Semaphore and concurrency limits
- Task cancellation

## 7. Rules

- No threads or multiprocessing.
- No real HTTP APIs initially.
- No external libraries.
- Implement incrementally.
- Understand each concept before moving forward.

**Definition of Done:** Build a working aggregator and independently explain its asynchronous execution flow.