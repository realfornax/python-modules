def ft_count_harvest_recursive():
    def resursive(n):
        if n == 0:
            return
        else:
            resursive(n - 1)
            print("Day", n)
    harvest = int(input("Days until harvest: "))
    resursive(harvest)
    print("Harvest time!")
