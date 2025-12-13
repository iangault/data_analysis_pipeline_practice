assert True
assert False
assert False, "that's false"

# if wahtever tru, it won't do anything;
# run all assert, pass, will maerk ar something not work

assert 3 + 3 == 6

def my_add(x, y):
    return x + y


my_add(1, 2)

assert my_add(1, 2) == 3

calculated = my_add(1, 2)
expected = 3
assert calculated == expected

# anythign watn pytest, it will look in a folder called test