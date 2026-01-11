from math import *

def TrapRecur(a, b, limit):
	h = (b - a)
	t1 = h / 2 * (sin(a) / a + sin(b) / b)
	while True :
		s = 0
		x = a + h / 2
		while True:
			s = s + sin(x) / x
			x = x + h / 2
			if x > b: break

		t2 = t1 / 2 + h / 2 * s
		h = h / 2
		t = t1
		t1 = t2
		if fabs(t2 - t) > limit: break

	return t2

def Romberg(a, b, limit):
	t2 = []
	s2 = []
	c2 = []
	r2 = []
	h = b - a
	t1 = h / 2 * (sin(a) / a + sin(b) / b)
	s1 = 0
	c1 = 0
	r1 = 0
	k = 1
	while True:
		s = 0
		x = a + h / 2
		while True:
			s = s + sin(x) / x
			x = x + h
			if x >= b:
				break
		t2.append(t1 / 2 + h / 2 * s)
		s2.append(t2[-1] + (t2[-1] - t1) / 3)
		if k == 1:
			k = k + 1
			h = h / 2
			t1 = t2[-1]
			s1 = s2[-1]
			continue
		else :
			c2.append(s2[-1] + (s2[-1] - s1) / 15)

		if k == 2:
			c1 = c2[-1]
			k = k + 1
			h = h / 2
			t1 = t2[-1]
			s1 = s2[-1]
			continue
		else :
			r2.append(c2[-1] + (c2[-1] - c1) / 63)

		if k == 3:
			r1 = r2[-1]
			c1 = c2[-1]
			k = k + 1
			h = h / 2
			t1 = t2[-1]
			s1 = s2[-1]
			continue
		else :
			if fabs(r2[-1] - r1) < limit:
				break
			else :
				r1 = r2[-1]
				c1 = c2[-1]
				k = k + 1
				h = h / 2
				t1 = t2[-1]
				s1 = s2[-1]

	print("k\t2^k",format("S", "^8s"),"\t", format('T', "^8s"), "\t",
	      format('C', "^8s"), "\t",format('R', "^8s") )
	lt2 = len(t2)
	for k in range(lt2):
		print(str(k) + "\t" + format(str(2**k), "2s"), end = "\t")

		print(format(t2[k], ".6f"), end = "\t")
		if len(s2) >= lt2 - k:
			print(format(s2[0], ".6f"), end = "\t")
			s2.remove(s2[0])
		if len(c2) >= lt2 - k:
			print(format(c2[0], ".6f"), end = "\t")
			c2.remove(c2[0])
		if len(r2) >= lt2 - k:
			print(format(r2[0], ".6f"), end = "\t")
			r2.remove(r2[0])
		print()


def main():
	steps = [2 ** x for x in range(1, 8)] #步长序列2， 4， 8， 16
	a, b = 0.0000001, 1
	MulTrapeRes = []
	for n in steps:
		res = 0
		h = (b - a) / n
		for k in range(1, n):
			x = a + k * h
			res = res + sin(x) / x

		res = res * 2 + sin(a) / a + sin(b) / b
		res = res * h / 2
		MulTrapeRes.append(res)

	MulSimpsonRes = []
	for n in steps:
		res1 = 0
		res2 = 0
		h = (b - a) / n
		for k in range(n):
			x = a + k * h
			#先算f(x(k+1/2))的累加和，再算f(x(k))的累加和
			mid_x = (x + a + (k + 1) * h) / 2
			res1 = res1 + sin(mid_x) / mid_x
			res2 = res2 + sin(x) / x

		res1 = res1 * 4
		res2 = (res2 - sin(a) / a) * 2
		res = (sin(a) / a + sin(b) / b + res1 + res2) * h / 6
		MulSimpsonRes.append(res)  #将某个步长下计算结果放入列表中

	#龙贝格算法计算sin(x)/x 在 0 到 1 上的积分
	print("龙贝格算法:\n计算sin(x)/x 在 0 到 1 上的积分：")
	Romberg(0.0000001, 1, 0.00000001)


main()



