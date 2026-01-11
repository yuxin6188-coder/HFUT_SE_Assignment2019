
import pandas as pd
from sklearn import model_selection
from sklearn.preprocessing import StandardScaler
from sklearn import tree
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.naive_bayes import GaussianNB
from sklearn.naive_bayes import BernoulliNB

plt.rcParams['font.sans-serif'] = ['SimHei']

spam = pd.read_csv(r'spambase.csv')
data = spam.iloc[:, 0:57]
target = spam.iloc[:, 57]


# 决策树
x_train, x_test, y_train, y_test = model_selection.train_test_split(data, target, test_size=0.3, random_state=1)

feature_name = spam.columns[0:57]  # 数据集中的列名
target_name = spam.columns[57]  # 数据集中的标签名字

# 构建一个criterion='gini'决策树模型，树深设置为4
dt = tree.DecisionTreeClassifier(criterion='gini', max_depth=4, random_state=0)  # 模型初始化
dt = dt.fit(x_train, y_train)  # 利用数据集进行训练，需要指定样本及其标签


result_test = dt.score(x_test, y_test)
result_train = dt.score(x_train, y_train)

print("使用gini训练集准确率：", result_train)
print("使用gini测试集准确率：", result_test)

# 数据可视化,画出决策树
plt.figure(figsize=(25, 20))
plot_tree(dt, filled=True, feature_names=feature_name, class_names=target_name)


# 构建一个criterion='entropy'决策树模型，树深设置为4
dt = tree.DecisionTreeClassifier(criterion='entropy', max_depth=4, random_state=0)  # 模型初始化
dt = dt.fit(x_train, y_train)  # 利用数据集进行训练，需要指定样本及其标签

result_test = dt.score(x_test, y_test)
result_train = dt.score(x_train, y_train)

# 预测的准确度（计算训练误差）
print("使用entropy训练集准确率：", result_train)
print("使用entropy测试集准确率：", result_test)


# 数据可视化,画出决策树
plt.figure(figsize=(25, 20))
plot_tree(dt, filled=True, feature_names=feature_name, class_names=target_name)


test = []
test2 = []  # 保存每一次测试的结果
for i in range(3, 31):
    clf = tree.DecisionTreeClassifier(max_depth=i+1, random_state=30, splitter="random")
    clf = clf.fit(x_train, y_train)
    score = clf.score(x_train, y_train)
    test.append(score)
    score = clf.score(x_test, y_test)
    test2.append(score)
plt.figure(figsize=(8, 6))
plt.plot(range(3, 31), test, color="red", label="训练")
plt.plot(range(3, 31), test2, color="blue", label="测试")
plt.xlabel("树深")
plt.ylabel("准确率")
plt.legend()
plt.show()


# 支持向量机SVM
# 对训练集和测试集的X正则化
standardizer = StandardScaler()
X_std = standardizer.fit_transform(x_train)
standardizer = StandardScaler()
X_std_test = standardizer.fit_transform(x_test)

# 建立包括数据标准化预处理和SVM建模的管道模型
pipeline = Pipeline(
    [('scaler', StandardScaler()),  # StandardScaler()是转换器
     ('svc', SVC())])  # svc是估计器

# 利用管道模型对训练集进行拟合
pipeline.fit(x_train, y_train)

# 输出管道模型的的SVM模型评分
print("SVM管道模型评分:", pipeline.score(x_test, y_test))

# 建立包括数据标准化预处理和SVM建模的管道模型
mp = make_pipeline(StandardScaler(), SVC())

# 利用管道模型对训练集进行拟合
mp.fit(x_train, y_train)

# 设置网格搜索参数
param = {'svc__C': [1, 2, 3, 10, 100], 'svc__kernel': ["linear", "poly", "sigmoid", "rbf"]}

# 建立管道
pipe_cv = Pipeline([('scaler', StandardScaler()), ('svc', SVC())])

# 建立网格搜索模型,将管道模型加入网格搜索
grid = GridSearchCV(estimator=pipe_cv, param_grid=param, cv=3)

# 对训练集进行拟合
grid.fit(x_train, y_train)
print('运行结果：')
print('----------------------------')
print('交叉验证得分：', grid.best_score_)
print('模型最优参数：', grid.best_params_)
print('测试集得分：', grid.score(x_test, y_test))

# 使用线性SVM
clf_linear = SVC(kernel='linear', C=100)
clf_linear.fit(X_std, y_train)
print("线性SVM得分：", clf_linear.score(X_std_test, y_test))


# 朴素贝叶斯

clf2 = MultinomialNB()
clf2.fit(x_train, y_train)
print("先验为多项式分布朴素贝叶斯得分：", clf2.score(x_test, y_test))


clf3 = GaussianNB()
clf3.fit(x_train, y_train)
print("先验为高斯分布朴素贝叶斯测试集得分：", clf3.score(x_test, y_test))

clf4 = BernoulliNB()
clf4.fit(x_train, y_train)
print("先验为伯努利分布朴素贝叶斯测试集得分：", clf4.score(x_test, y_test))



