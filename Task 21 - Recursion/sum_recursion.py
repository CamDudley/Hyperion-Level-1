#Define a function which takes two arguments
def func_integer(list, index_point):

    if index_point == 0:
        return list[0]
    
    return list[index_point]+ func_integer(list, index_point -1)

print(func_integer([1, 4, 5, 3, 12, 16], 4))