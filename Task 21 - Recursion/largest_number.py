def largest_num(numbers):

    if len(numbers) == 1:
        return numbers[0]
    
    index_zero = numbers[0]
    left_over_max = largest_num(numbers[1:])

    if index_zero > left_over_max:
        return index_zero
    
    else:
        return left_over_max


print(largest_num([1, 5, 7, 2, 24]))