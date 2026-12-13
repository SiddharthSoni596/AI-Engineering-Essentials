def first_half(items):
    for item in items[: len(items) // 2]:
        yield item

def second_half(items):
    for item in items[len(items) // 2 : ]:
        yield item

def all_items(items):
    # for x in first_half(items):
    #     yield x
    yield from first_half(items)
    yield from second_half(items)
    # for y in second_half(items):
    #     yield y
print(list(all_items(items = list("ABCDEF") ) ) )