from math import *

def NewDownMountain(x, e, N, M):
	k = 0
	i = 0
	x0 = x
	while True:
		if 3 * x0 * x0 - 1 == 0:
			print("奇异标志")
			break
		else :
			l = 0
			r = 1
			while True:
				x1 = x0 - r * (x0 ** 3 - x0 - 1) / (3 * x0 * x0 - 1)
				if fabs(x1) < fabs(x0):
					i = i + 1
					r = r * 0.5
					if i >= M:
						return False
				else :
					break
			if fabs(x1 - x0) < e:
				print("迭代结果：", format(x1, ".1f"))
				return True
			else :
				k = k + 1
				x0 = x1
		if k >= N:
			return False

def main():
	x0 = [0.4 + h * 0.1 for h in range(5)]
	e = 0.001
	N = 1000
	M = 1000
	n = len(x0)
	print("牛顿下山法计算x^3 - x - 1 = 0的根：（误差限，0.001，最大迭代次数1000，最大下山次数1000）")
	print("")
	for i in range(n):
		print("初值 :", format(x0[i], ".1f"), end = ",")
		if not NewDownMountain(x0[i],e,N,M) :
			print("迭代失败")


main()