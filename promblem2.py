inputs = int(input())
lst = []
for i in range(inputs):
    number = int(input())
    lst.append(number)

sets = int(input())

def high(lst,sets):
    new_lst= []
    n = 0
    for _ in range((len(lst) - sets)+1):
        total =0
        for i in range(n, sets+n):
            total = total + (lst[i])
        n +=1
        new_lst.append(total)
     
    new_lst.sort()
    a = len(new_lst) -1
    print(new_lst)
        
high(lst,sets)
