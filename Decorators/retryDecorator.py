import time
from functools import wraps,cache



def retry(max_retries = 3,delay = 1.0,backoff = 2.0):
    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            current_delay = delay
            last_exception = None
            for attempt in range(max_retries+1):
                try:
                    return func(*args,**kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_retries:
                        print(f"Attempt #{attempt} failed: {e}."
                              f"Retrying in {current_delay}")
                        time.sleep(current_delay)
                        current_delay += backoff
            return last_exception
        return wrapper
    return decorator

if __name__ == '__main__':
    failures_left = 3
    @retry(max_retries=4,delay=1,backoff=2)
    def call_embeddings_api(text):
        global failures_left
        if failures_left > 0:
            failures_left -= 1
            raise ConnectionError("API Timeout")
        return [0.1,0.2,0.3]

    # decr = retry(max_retries=4,delay=1,backoff=2)
    # wrapperObj = decr(func=call_embeddings_api)
    # output = wrapperObj("Hello AI Engineering")

    output = call_embeddings_api(text="Hello Ai")
    print(output)

