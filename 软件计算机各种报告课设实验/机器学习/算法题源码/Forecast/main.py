import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']

adv = pd.read_csv("B1.csv")  # 读取文档
# print(adv)

x = np.array(adv.wechat)#获得x
# x1=np.array(adv.weibo)
# x2=np.array(adv.others)
y = np.array(adv.sales)
#获得销量y
x1 = sorted(x)#对.csv文件的广告费用进行排序



coef = np.polyfit(x,y,10)
y_fit = np.poly1d(coef)
print(coef)
print(y_fit)
n1 = y_fit(200)
print("微博广告投入为200元时,预计销售额为：",n1)
n2 = y_fit(300)
print("微信广告投入为300元时,预计销售额为：",n2)

plt.figure(figsize=(8, 6))
plt.scatter(x, y, marker='o', label='初始数据')
plt.plot(x1, y_fit(x1), ls='-', c='red', label='拟合值')
plt.legend()
plt.show()  # 得到wechat和sales的散点图
# 发现只有wechat和sales有线性关系，所以是一元线性回归
