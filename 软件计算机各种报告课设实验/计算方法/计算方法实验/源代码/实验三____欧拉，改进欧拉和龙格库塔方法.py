import math


a, b = input("输入求解区间，默认左右都是闭区间，以空格分隔：").split()
a, b = eval(a), eval(b)
h = 0.1
steps = int((b - a) / h)
X = [eval(format(a + (x + 1) * h, ".1f")) for x in range(steps)]
RightY = [eval(format(math.sqrt(1 + 2 * x))) for x in X]
YY = []
OulerY = []
RangeY = []

def Ouler():
	print("欧拉方法求解微分方程：")
	OulerYY = []
	XX = []
	print("请输入初值(输入1)：")
	OulerYY.append(eval(input())) #1
	lenx = len(X)
	for xx in range(0, lenx):
		XX.append(h*xx)
	for k in range(1, lenx+1):
		y = OulerYY[k-1] + h * (OulerYY[k-1] - 2 * XX[k-1] / OulerYY[k-1])
		OulerYY.append(y)
		YY.append(y)

	print("欧拉方法计算微分方程:")
	print(format("Xn", "^5s"), "\t\t", format("OYn", "^5s"), "\t\t", format("RYn", "^5s"))
	for k in range(lenx):
		print(format(X[k], ".6f"), "\t", format(YY[k], ".6f"), "\t", format(RightY[k], ".6f"))

def ImproveOuler():
	print("改进的欧拉方法计算微分方程")

	print("请输入初值x0, y0:（输入0 1）")
	x0, y0 = [eval(x) for x in input().split()]
	for n in range(steps):
		x1 = x0 + h
		yp = y0 + h * (y0 - (2 * x0) / y0)
		yc = y0 + h * (yp - (2 * x1) / yp)
		y1 = (yc + yp) / 2.0
		OulerY.append(y1)
		x0 = x1
		y0 = y1

	lenx = len(X)
	leny = len(OulerY)
	print("lenx is ", lenx, "leny is ", leny)
	print("改进的欧拉方法计算微分方程:")
	print(format("Xn", "^5s"), "\t\t", format("OYn", "^5s"), "\t\t", format("RYn", "^5s"))
	for k in range(lenx):
		print(format(X[k], ".6f"), "\t", format(OulerY[k], ".6f"), "\t", format(RightY[k], ".6f"))

def Rung_Kutta():

	print("4阶龙格库塔方法计算微分方程：（输入0 1）")
	print("请输入初值：")
	x0, y0 = [eval(x) for x in input().split()] #0， 1
	for n in range(steps):
		x1 = x0 + h
		k1 = y0 - (2 * x0) / y0
		t = (h / 2) * k1
		k2 = y0 + t - (2 * x0 + h) / (y0 + t)
		t = (h / 2) * k2
		k3 = y0 + t - (2 * x0 + h) / (y0 + t)
		t = h * k3
		k4 = y0 + t - (2 * (x0 + h)) / (y0 + t)
		y1 = y0 + (k1 + 2 * k2 + 2 * k3 + k4) * h / 6
		RangeY.append(y1)
		x0 = x1
		y0 = y1

	lenx = len(X)
	print("经典4阶龙格库塔格式计算微分方程:")
	print(format("Xn", "^5s"), "\t\t", format("Yn", "^5s"), "\t\t", format("RYn", "^5s"))
	for k in range(lenx):
		print(format(X[k], ".6f"), "\t", format(RangeY[k], ".6f"), "\t", format(RightY[k], ".6f"))
def printall():
	print(format("X", "^5s"), "\t\t", format("y(4阶龙格)", "^5s"), "\t", format("y(改进)", "^5s"), "\t", format("y(欧拉)", "^5s"), "\t", format("y(精确)", "^5s"))
	for k in range(10):
		print(format(X[k], ".6f"), "\t", format(RangeY[k], ".6f"), "\t", format(OulerY[k], ".6f"), "\t", format(YY[k], ".6f"),"\t", format(RightY[k], ".6f"))

Ouler()
print()
ImproveOuler()
print()
Rung_Kutta()
printall()
print()