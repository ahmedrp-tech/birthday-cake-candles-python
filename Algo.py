def max_(candles):
    max_n= 0
    for i in candles:
        if i > max_n:
            max_n = i
    return max_n

def count_(candles,task):
    count_n = 0
    for i in candles:
        if i == task:
            count_n +=1
    return count_n

def BirthDayCakeCandle(candles):
    the_tallest = max_(candles)
    size = len(candles)
    count_the_tallest_candles = count_(candles,the_tallest)
    mid_index = size // 2

    if size % 2 == 0 :
        left_direction = candles[:mid_index]
        right_direction = candles[mid_index:]
        is_symmetric  =(left_direction == right_direction[::-1])
    else:
        if candles[mid_index] == the_tallest:
            left_direction = candles [:mid_index]
            right_direction = candles[mid_index+1:]
            is_symmetric  =(left_direction == right_direction[::-1])
        else:
            is_symmetric = False
    return the_tallest , count_the_tallest_candles , is_symmetric

candles = [4,4,2,1]

the_tallest_can , num_of_tallest_candles , symmetric = BirthDayCakeCandle(candles)
print(f'the_tallest_candles -> {the_tallest_can}')
print(f'num _of_them -> {num_of_tallest_candles}')
print(f'symmetric -> {symmetric}')
print('-*-' * 30)