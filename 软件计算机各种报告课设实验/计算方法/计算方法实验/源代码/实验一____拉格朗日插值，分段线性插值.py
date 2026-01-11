import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def Language(data, x, XX):
	n = len(data)
	y = 0
	for k in range(0, n):
		t = 1
		for j in range(0, n):
			if j != k:
				s = (x - XX[j]) / (XX[k] - XX[j])
				t = t * s

		y = y + t * data[k]

	return y #k = n 时算法退出，返回y

def DividLinear(data, x, xx):
	k = 0
	n = len(xx)
	for k in range(n):
		if xx[k] <= x <= xx[k + 1]:
			break
	p = data[k]     * ((x - xx[k + 1]) / (xx[k] - xx[k + 1])) +\
	    data[k + 1] * ((x - xx[k]) / (xx[k + 1] - xx[k]))
	return p

def main():
	# 提示输入区间长度，插值结点数，预测点
	LengthOfInterval = eval(input("请输入区间长度：（输入10）"))
	n = eval(input("请输入划分结点数：（输入10）"))
	a = list(input("请输入预测点（多于一个请以空格分隔）（输入0.5 4.5）：").split())

	XX = [i for i in range( -5, 6 )]
	predictPoints = [eval(x) for x in a]
	y = np.array([1 / (1 + i * i) for i in range(-5, 6)])
	data = pd.Series(y)
	resultL = []
	resultD = []
	for pre in predictPoints:
		resultL.append(Language(data, pre, XX))
		resultD.append(DividLinear(data, pre, XX))

	print("X\t\ty(精确值)\ty(拉格朗日)\ty(分段线性)\t误差(拉)\t\t误差(分)")
	n = len(y)
	lp = len(predictPoints)
	for i in range(lp):
		# 找x在第几个区间
		for k in range( n ):
			if XX[k] < predictPoints[i] < XX[k + 1]:
				break
		x = predictPoints[i]
		trueX = 1 / (1 + x * x)
		print(x, "\t", format(trueX, ".6f"), "\t", format(resultL[i], ".6f"),
		      "\t", format(resultD[i], '.6f'), "\t", format(resultL[i] - trueX, ".6f"),
		      "\t", format(resultD[i] - trueX, '.6f'))
	#可视化
	xxx = np.linspace(-5, 5, 1000)
	yL = []
	for i in xxx:  #计算拉格朗日插值结果
		yL.append(Language(data, i, XX))

	yD = []
	for i in xxx:  #计算分段线性插值结果
		yD.append(DividLinear(data, i, XX))

	y = [1 / (1 + i * i) for i in xxx]
	plt.plot(xxx, y, color='b')
	plt.plot(xxx, yD,color='g')
	plt.plot(xxx, yL,color='r')
	plt.legend(["Original", "Divide Linear", "Language"])
	plt.show()

main()