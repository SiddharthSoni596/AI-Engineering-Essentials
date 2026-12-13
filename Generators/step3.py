import time
from random import randint, seed, choice

seed(10)

products = ["mug","pen","pencil","eraser",
            "chair","desk","tripod","alram"]

def pagination(items, page_size):
    for i in range(0,len(items),page_size):
        yield items[i : i + page_size]

def filter_catalog(catalog,filter_stock_level):
    for page in pagination(items=catalog,page_size=3):
        available = [p for p in page if p["stock"] > filter_stock_level ]
        if available:
            yield available


cnt = 0
TOTAL_PRODUCTS = 10_000_000
filter_stock_level = 500
catalog = [
    {"name":choice(products),"stock":randint(1,1000)}
    for _ in range(TOTAL_PRODUCTS)
]
start = time.perf_counter()
for product in filter_catalog(catalog=catalog,filter_stock_level=filter_stock_level):
    cnt += 1
elapsed = time.perf_counter() - start
print(f"Total : {TOTAL_PRODUCTS} out of which products more than {filter_stock_level} stock inventory is {cnt} \n"
      f"Took : {elapsed : .2f}")




