def avg(lst):
    total_sum = 0
    d = 0
    for i in lst:
        total_sum = total_sum + i
        d = d+1
    if d==0:
        return 0
    avg = total_sum/d
    return avg

my_list = [1,2,3,4,5]
print(avg(my_list))