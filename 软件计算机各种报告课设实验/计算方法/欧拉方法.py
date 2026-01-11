import math

a, b = input("请输入微分方程的区间，左右以空格分隔：").split()
a, b = eval(a), eval(b)
h = 0.1
steps = int((b - a) / h)
X = [eval(format(a + x * h, ".1f")) for x in range(steps)]
RightY = [eval(format(x + math.e ** (-x))) for x in X]
OulerY = [1]
lenx = len(X)
for k in range(1, lenx):
	y2 = OulerY[-1] + h * (-OulerY[-1] + X[k - 1] + 1)
	OulerY.append(y2)

print("欧拉方法计算微分方程:")
print(format("Xn", "^5s"), "\t", format("OYn", "^5s"), "\t", format("RYn", "^7s"))
for k in range(lenx):
	print(format(X[k], ".4f"), "\t", format(OulerY[k], ".4f"), "\t", format(RightY[k], ".4f"))
# # @Author:    Someone-LikeU
# # @FileName:  实验五.py
# # @Time:      2019/4/3 15:55
# # @SoftWare:  PyCharm
#
# import math
# a, b = input("输入求解区间，默认左右都是闭区间，以空格分隔：").split()
# a, b = eval(a), eval(b)
# h = 0.1
# steps = int((b - a) / h)
# X = [eval(format(a + (x + 1) * h, ".1f")) for x in range(steps)]
# RightY = [eval(format(math.sqrt(1 + 2 * x))) for x in X]
#
# def Ouler():
# 	print("欧拉方法求解微分方程：")
# 	OulerY = []
# 	print("请输入初值：")
# 	OulerY.append(eval(input())) #1
# 	lenx = len(X)
# 	for k in range(1, lenx):
# 		y2 = OulerY[-1] + h * (OulerY[-1] - (2 * X[k - 1]) / OulerY[-1])
# 		OulerY.append(y2)
#
# 	print("欧拉方法计算微分方程:")
# 	print(format("Xn", "^5s"), "\t", format("OYn", "^5s"), "\t", format("RYn", "^5s"))
# 	for k in range(lenx):
# 		print(format(X[k], ".6f"), "\t", format(OulerY[k], ".6f"), "\t", format(RightY[k], ".6f"))
#
# def ImproveOuler():
# 	print("改进的欧拉方法计算微分方程")
# 	OulerY = []
# 	print("请输入初值x0, y0:")
# 	x0, y0 = [eval(x) for x in input().split()]
# 	for n in range(steps):
# 		x1 = x0 + h
# 		yp = y0 + h * (y0 - (2 * x0) / y0)
# 		yc = y0 + h * (yp - (2 * x1) / yp)
# 		y1 = (yc + yp) / 2.0
# 		OulerY.append(y1)
# 		x0 = x1
# 		y0 = y1
#
# 	lenx = len(X)
# 	leny = len(OulerY)
# 	print("lenx is ", lenx, "leny is ", leny)
# 	print("改进的欧拉方法计算微分方程:")
# 	print(format("Xn", "^5s"), "\t", format("OYn", "^5s"), "\t", format("RYn", "^5s"))
# 	for k in range(lenx):
# 		print(format(X[k], ".4f"), "\t", format(OulerY[k], ".4f"), "\t", format(RightY[k], ".4f"))
#
# def Rung_Kutta():
# 	RangeY = []
# 	print("4阶龙格库塔方法计算微分方程：")
# 	print("请输入初值：")
# 	x0, y0 = [eval(x) for x in input().split()] #0， 1
# 	for n in range(steps):
# 		x1 = x0 + h
# 		k1 = y0 - (2 * x0) / y0
# 		t = (h / 2) * k1
# 		k2 = y0 + t - (2 * x0 + h) / (y0 + t)
# 		t = (h / 2) * k2
# 		k3 = y0 + t - (2 * x0 + h) / (y0 + t)
# 		t = h * k3
# 		k4 = y0 + t - (2 * (x0 + h)) / (y0 + t)
# 		y1 = y0 + (k1 + 2 * k2 + 2 * k3 + k4) * h / 6
# 		RangeY.append(y1)
# 		x0 = x1
# 		y0 = y1
#
# 	lenx = len(X)
# 	print("经典4阶龙格库塔格式计算微分方程:")
# 	print(format("Xn", "^5s"), "\t", format("RYn", "^5s"), "\t", format("Yn", "^5s"))
# 	for k in range(lenx):
# 		print(format(X[k], ".4f"), "\t", format(RangeY[k], ".4f"), format(RightY[k], ".4f"))
#
# Ouler()
# print()
# ImproveOuler()
# print()
# Rung_Kutta()