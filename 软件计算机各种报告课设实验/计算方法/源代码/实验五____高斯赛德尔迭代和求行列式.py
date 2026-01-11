import math
import numpy as np

def Gauss_Seidel():
	A = [[10, -1, -2], [-1, 10, -2], [-1, -1, 5]]  #新建一个空列表
	A = np.array(A, dtype = 'float32') #转换成numpy数组
	N = 1000      #最大迭代次数
	e = 0.0001    #误差限
	InitX = np.array([0.0] * 3, dtype = "float32")
	CalY = InitX.copy()
	nX = len(InitX)
	B = np.array([7.2, 8.3, 4.2])
	IsDone = False
	print("（1）高斯塞德尔迭代计算过程如下表，误差限为0.0001")
	print("k\tx1(k)\tx2(k)\tx3(k)")
	for k in range(N):  #外层最多迭代N次
		for i in range(nX):     #算Y[i], i从1到n
			s = np.dot(A[i], InitX)  #numpy的矩阵乘法方法
			CalY[i] = (B[i] - s.sum() + A[i][i] * InitX[i]) / A[i][i]

		print(k + 1, end = "\t")
		for i in range(nX):
			print(format(CalY[i], ".5f"), end = "\t")
		print()
		M = np.abs(CalY - InitX)  #找max|yi - xi|
		if M.max() < e:     #然后判断这个最大值是否小于误差限，小于则输出结果，然后退出
			IsDone = True
		else :
			InitX = CalY.copy()

		if IsDone == True:
			break
	else:
		print("迭代失败")

def ChooseMainElement(A, k, n, B):
	d = A[k][k]
	l = k
	i = k + 1
	while i != n:
		if math.fabs(A[i][k]) > math.fabs(d):
			A[i][k] = d
			l = i
		i = i + 1

	if d == 0:
		print("奇异标志")
		return False
	elif l == k:
		return True
	else :
		for j in range(k, n):
			t = A[l][j]
			A[l][j] = A[k][j]
			A[k][j] = t

		t = B[k]
		B[k] = B[l]
		B[l] = t

	return True

def Gauss_movefactor():
	A = [[ 3, -2,  1,  4],
	     [-7,  5, -3, -6],
	     [ 2,  1, -1,  3],
	     [ 4, -3,  2,  8]]
	n = len(A)
	print("（2）用选主元高斯消元法计算行列式\n")
	for i in range(n):
		for j in range(n):
			print(format(A[i][j], "3d"), end = " ")
		print()
	sign = 0

	for i in range(n):
		t = i
		m = A[i][i]
		for j in range(i + 1, n):
			if math.fabs(m) < math.fabs(A[j][i]):
				m = A[j][j]
				t = j

		if t != i:
			sign = sign + 1
			for j in range(i, n):
				tmp = A[i][j]
				A[i][j] = A[t][j]
				A[t][j] = tmp

		for j in range(i + 1, n):
			tmp = A[j][i] / A[i][i]
			for k in range(i, n):
				A[j][k] = A[j][k] - A[i][k] * tmp


	result = 1
	for i in range(n):
		result = result * A[i][i]

	print("的值为：", round(result) if sign % 2 == 0 else round(-result))

Gauss_Seidel()
print()
Gauss_movefactor()
