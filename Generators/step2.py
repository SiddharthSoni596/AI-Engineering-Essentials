def get_numbers():
    n = 0
    while True:
        n += 1
        yield n

numbs = get_numbers()

print(next(numbs))
print(next(numbs))
print(next(numbs))