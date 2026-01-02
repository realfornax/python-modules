def resursive(n: int):
	if n == 0:
		return 1
	else:
		resursive(n - 1)
		print("Day", n)


def ft_count_harvest_recursive():
	harvest = int(input("Days until harvest: "))
	resursive(harvest)
	print("Harvest time!")