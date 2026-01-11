def chashang(data, XX):
	res = 0
	n = len(data)
	for k in range(n):
		s = 1
		for j in range(n):
			if j != k:
				s = s * (XX[k] - XX[j])
		print("s is ", s, )
		res = res + data[k] / s
		print("res is ", res)

	return res

XX = [x for x in range(1, 5)] #x from 1 to 4
print("xx is ", XX)
y = [x * x * x * 2 + 5 for x in XX] #f(x) = 2*x^3 + 5
print("xx is ", XX)
print("y is ", y)
print(chashang(y,XX))