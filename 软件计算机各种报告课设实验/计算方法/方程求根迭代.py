import math

x0 = 1.5
while True:
	xk = math.pow(1 + x0 * x0, 1 / 3)
	if math.fabs(xk - x0) < 0.001:
		break
	else :
		x0 = xk

print(xk)