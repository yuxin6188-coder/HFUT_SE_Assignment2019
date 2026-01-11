import math

a, b = input("输入微分方程的区间，默认左右都是闭区间，以空格分隔：").split()
a, b = eval(a), eval(b)
h = 0.2
steps = int((b - a) / h)
print("steps = ", steps)
X = [eval(format(a + (x + 1) * h, ".1f")) for x in range(steps)]
print(X)
RightY = [eval(format(x + math.e ** (-x))) for x in X]
OulerY = []
x0, y0 = 0.0, 1
for n in range(steps):
	x1 = x0 + h
	yp = y0 +  h * (-y0 + x0 + 1)
	yc = y0 +  h * (-yp + x1 + 1)
	y1 = (yc + yp) / 2.0
	OulerY.append(y1)
	x0 = x1
	y0 = y1

lenx = len(X)
leny = len(OulerY)
print("lenx is ",lenx,"leny is ",leny)
print("改进的欧拉方法计算微分方程:")
print(format("Xn", "^5s"), "\t", format("OYn", "^5s"), "\t", format("RYn", "^7s"))
for k in range(lenx):
	print(format(X[k], ".4f"), "\t", format(OulerY[k], ".4f"), "\t", format(RightY[k], ".4f"))
