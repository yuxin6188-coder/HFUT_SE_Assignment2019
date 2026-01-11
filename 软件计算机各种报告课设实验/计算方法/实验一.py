# @Author:    Someone-LikeU
# @FileName:  实验一.py
# @Time:      2019/4/4 16:42
# @SoftWare:  PyCharm

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import math

def Language(data, x, XX): #data是np数组，每个元素是y值
   n = len(data)  #先求得有多少个数据n
   y = 0
   for k in range(0, n):
      t = 1
      for j in range(0, n): #算基函数
         if j != k:
            s = (x - XX[j]) / ( XX[k] - XX[j]) #k, j are x[k], x[j]
            t = t * s

      y = y + t * data[k]

   return y #上面k = n 时算法退出，返回y值

def DividLinear(data, x, xx):
   #data是已知结点的y值，一个pd数组，x是待预测点
   k = 0
   n = len(xx)
   for k in range(n):  #找到x在第几个区间
      if xx[k] <= x <= xx[k + 1]:
         break
   #一次插值公式
   p = data[k]     * ((x - xx[k + 1]) / (xx[k] - xx[k + 1])) +\
       data[k + 1] * ((x - xx[k]) / (xx[k + 1] - xx[k]))
   return p

def Newton(datas):
   # print(datas)
   #datas是传入的x点的列表
   results = [datas[0]]
   le = len(datas)
   for n in range(1, le):
      res = 0
      for k in range(0, n + 1):
         temp = 1
         for j in range(0, n + 1):
            if k != j:
               temp = temp * (datas[k] - datas[j])
         temp = math.sqrt(datas[k]) / temp
         res = res + temp
      results.append(res)
   return results

if __name__ == '__main__':
   
   # 提示输入区间长度，插值结点数，预测点
   print("实验一：采用拉格朗日插值和分段线性插值计算函数值：")
   LengthOfInterval = eval(input("请输入区间长度："))
   n = eval(input("请输入划分结点数："))
   a = list(input("请输入预测点（多于一个请以空格分隔）：").split())

   XX = [i for i in range( -5, 6 )]
   predictPoints = [eval(x) for x in a]
   y = np.array([1 / (1 + i * i) for i in range(-5, 6)]) #先求得y值放到numpy数组中
   data = pd.Series(y) #一维数组
   resultL = [] #拉格朗日插值结果
   resultD = [] #分段插值结果
   for pre in predictPoints:  #循环计算每个待预测值
      resultL.append(Language(data, pre, XX))
      resultD.append(DividLinear(data, pre, XX))

   #输出结果
   print("X\ty(精确值)\ty(拉格朗日)\ty(分段线性)\t误差(拉)\t误差(分)")
   n = len(y)
   lp = len(predictPoints)
   for i in range(lp):
      # 先找到x在第几个区间
      for k in range( n ):
         if XX[k] < predictPoints[i] < XX[k + 1]:
            break
      x = predictPoints[i]
      trueX = 1 / (1 + x * x)
      print(x, "\t", format(trueX, ".6f"), "\t", format(resultL[i], ".6f"),
            "\t", format(resultD[i], '.6f'), "\t", format(resultL[i] - trueX, ".6f"),
            "\t", format(resultD[i] - trueX, '.6f'))
   #然后可视化
   xxx = np.linspace(-5, 5, 1000) #-5到5等分1000个数据
   yL = []
   for i in xxx:  #计算拉格朗日插值结果
      yL.append(Language(data, i, XX))

   yD = []
   for i in xxx:  #计算分段线性插值结果
      yD.append(DividLinear(data, i, XX))

   y = [1 / (1 + i * i) for i in xxx]  #真实值数组
   plt.plot(xxx, y)  #真实值曲线
   plt.plot(xxx, yD) #分段线性插值曲线
   plt.plot(xxx, yL) #拉格朗日插值曲线
   plt.legend(["Original", "Divide Linear", "Language"]) #曲线标签
   plt.show()

   print("实验二：用牛顿插值求根号5的近似值：")
   X = [1, 4, 9]
   Res = Newton(X)
   pre  = eval(input("请输入待求点："))
   y = X[0] + Res[1] * (pre - X[0]) + Res[2] * (pre - X[0]) * (pre - X[1])
   print("X\ty(精确值)\ty(牛顿插值)\t误差\t")
   true = math.sqrt(pre)
   print(pre, "\t", true, "\t", y, "\t", true - y)

