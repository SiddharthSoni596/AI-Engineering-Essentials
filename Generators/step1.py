def read_orders():
    print("about to yield order 1")
    yield "order 1"
    print("about to yield order 2")
    yield "order 2"
    print("about to yield order 3")
    yield "order 3"

gen = read_orders()


for order in gen:
    print(order)

print(list(gen))

# Pause  > Resume > Pause


