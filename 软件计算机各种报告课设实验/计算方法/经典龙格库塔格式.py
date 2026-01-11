import math

a, b = input("输入微分方程的区间，默认左右都是闭区间，以空格分隔：").split()
a, b = eval(a), eval(b)
h = 0.4
steps = int((b - a) / h)
X = [eval(format(a + (x + 1) * h, ".1f")) for x in range(steps)]
RangeY = []
x0, y0 = 0, 1
for n in range(steps):
	x1 = x0 + h
	k1 = -y0 + x0 + 1
	k2 = -(y0 + k1 * h / 2) + (x0 + h / 2) + 1
	k3 = -(y0 + k2 * h / 2) + (x0 + h / 2) + 1
	k4 = -(y0 + k3 * h) + x1 + 1
	y1 = y0 + (k1 + 2 * k2 + 2 * k3 + k4) * h / 6
	RangeY.append(y1)
	x0 = x1
	y0 = y1

lenx = len(X)
print("经典4阶龙格库塔格式计算微分方程:")
print(format("Xn", "^5s"), "\t", format("OYn", "^5s"), "\t", format("RYn", "^7s"))
for k in range(lenx):
	print(format(X[k], ".4f"), "\t", format(RangeY[k], ".4f"))