import sys
def get_least(lst: list) -> dict:
    i = 0
    o = 0
    least = lst[0]
    while (i < 1):
        l = (i + 1)
        while (l < len(lst)):
            if (lst[l] < least):
                least = lst[l]
                o = l
            l+=1
        break
    return (o)

def get_most(lst: list) -> dict:
    i = 0
    o = 0
    most = lst[0]
    while ( i < len(lst)):
        l = (i + 1)
        while (l < len(lst)):
            if (lst[l] > most):
                most = lst[l]
                o = l
            l+=1

        break
    return (o)

def  ft_inventory_system() -> list:
    argv = (sys.argv[1:])
    i = 0
    arr = []
    lst = []
    while (i < len(sys.argv[1:])):
        value = str(argv[i])
        spl = value.split(":")
        arr.append(list(spl))
        i+=1
    #lst = []
    i = 0
    while (i < len(arr)):
        n = 0
        m = 0
        while (n < len(lst)):
            if (arr[i][0] == lst[n][0]):
                print(f"Redundant item '{lst[n][0]}' - discarding")
                m+=1
                break
            n+=1
        if (m == 0):
            try:
                arr[i][1] = int(arr[i][1])
                lst.append(arr[i])
            except IndexError:
                print(f"Error - invalid parameter '{arr[i][0]}'")
            except ValueError as e:
                print (f"Quantity error for '{arr[i][0]}': {e}")
        i+=1
    return (lst)

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    dic = dict(ft_inventory_system())
    print(f"Got inventory: {dic}")
    lst = list(dic.keys())
    print(f"Item list: {lst}")
    total = list(dic.values())
    print(f"Total quantity of the {len(total)} items: {sum(total)}")
    i = 0
    while (i < len(lst)):
           print(f"Item {lst[i]} represents {round((total[i] / sum(total) * 100), 1)}%")
           i+=1
    print(f"Item most abundant: {lst[get_most(total)]} whith quantity {total[get_most(total)]}")
    print(f"Item least abundant: {lst[get_least(total)]} whith quantity {total[get_least(total)]}")
    dic.update({"magic_tim": 1})
    print(f"Updated inventory: {dic}")

