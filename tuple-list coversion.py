
mixed = (5, "apple", 12, 3, "banana", 20)
lst = list(mixed)
lst = [x for x in lst if not (isinstance(x, int) and x < 10)]
new_tuple = tuple(lst)
print(new_tuple)