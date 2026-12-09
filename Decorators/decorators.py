import time
from functools import wraps


def timing(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        """ wrapper for the decorator """
        start = time.perf_counter()
        result = func(*args,**kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed : .2f}s")
        return result
    return wrapper

if __name__ == '__main__':
    @timing
    def slow_embeddings():
        """ Take input as text and produce the embedding vector """
        time.sleep(0.5)
        return [0.1,0.2,0.3]

    print(slow_embeddings.__doc__)
    result = slow_embeddings()
    print(result)

    # slow_embedding = timing(func=slow_embeddings)
    # print(slow_embedding.__doc__)
    # print(slow_embedding("Hello World")) #calls wrapper("Hello World")
    # print("#"*20)
    # print(timing(slow_embeddings)("Hello Decorator") ) #calls wrapper("Hello World")



