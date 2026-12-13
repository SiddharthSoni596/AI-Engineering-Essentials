# Sending and Resuming : What happens At Yield

def running_total(prices):
    print("starting")
    total = 0
    for price in prices:
        total += price
        print("About to yield ")
        yield total
        print("Woke up, total still :  ",total)
    print("loop ended")

g = running_total([1,2,3])

print("-----")
print(next(g))
print("-----")
print(next(g))
print("-----")
print(next(g))

