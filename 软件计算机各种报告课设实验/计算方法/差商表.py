# @Author:    Someone-LikeU
# @FileName:  实验四.py
# @Time:      2019/4/3 15:55
# @SoftWare:  PyCharm

def chashangTable(X, Y, order):
	localY = [yy for yy in Y] #暂存原来的函数值
	temp = []
	print("x:\t", end = "")
	for x in X:
		print(x, "\t", end = "")

	print("\nf(x):", end = "")
	for yy in Y:
		print(format(yy, ".4f"), "\t", end = "")

	for i in range(order):
		print("\n" + str(i + 1) + "阶:", "\t", end = "")
		for j in range(i + 1):
			print(" "*6, "\t", end = "")
		n = len(localY)
		for k in range(n - 1):
			temp.append((localY[k + 1] - localY[k]) / (i + 1))

		for t in temp:
			print(format(t, ".4f"), "\t", end = "")

		localY = [t for t in temp]
		temp = []

def main():
	XX = [x for x in range(1, 7)] #x from 1 to 4

	y = [(x * x * x - 4 * x) for x in XX] #f(x) = 2*x^3 + 5
	print("f(x) = x^3 - 4*x")
	chashangTable(XX, y, 5)

main()