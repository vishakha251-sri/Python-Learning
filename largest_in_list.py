list = [0,2,3,6,8,9]

def find_largest(lst):
    largest = lst[0]
    for num in lst:
        if num > largest:
            largest = num
    return largest


print(find_largest("list"))