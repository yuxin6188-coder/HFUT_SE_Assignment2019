import math
import matplotlib.pyplot as plt
import pandas as pd

def Newthon(data, x, XX):
	p = data[0]
	y1 = []
	t = x - XX[0]
	n = len(data)
	for i in range(1, n):
		yy2 = 0
		for k in range(i + 1):
			yy1 = 1.0
			for j in range(i + 1):
				if k != j:
					yy1 = yy1 * (XX[k] - XX[j])
				else :
					continue

			yy2 = yy2 + (data[k] / yy1)
		y1.append(yy2)
	p = p + y1[0] * t + y1[1] * t * (x - XX[1])
	return p

def main():
	data = pd.Series([1, 2, 3])
	x = eval(input("输入数字:"))
	XX = [1, 4, 9]
	res = Newthon(data, x, XX)
	print("X\ty(精确值)\ty(牛顿插值)\t误差(牛顿插值)")
	truex = math.sqrt(x)
	print(x, "\t", format(truex, ".6f"), "\t", format(res,".6f"), "\t", format(truex - res, ".6f"))

main()