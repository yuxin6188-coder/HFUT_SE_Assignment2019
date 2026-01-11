from importlib import reload
import pymssql
import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow,QLineEdit

def consql():#声明定义链接数据库函数
    connect = pymssql.connect(host="127.0.0.1:1433",user="sa",password="20010611",database="EDUC",charset="utf8")# 服务器名,账户,密码,数据库名
    if connect:
        print("连接成功!")
    return connect

page=0#定义全局变量，用于表明所在页面

class Ui_MainWindow(object):
    #声明槽函数
    def makeSlot(self):
        self.pushButton.clicked[bool].connect(lambda :self.log_succesful())
        self.pushButton_3.clicked[bool].connect(lambda: self.data_show())
        self.pushButton_4.clicked[bool].connect(lambda: self.data_add())
        self.pushButton_5.clicked[bool].connect(lambda: self.data_delete())
        self.pushButton_6.clicked[bool].connect(lambda: self.data_change())
        self.pushButton_7.clicked[bool].connect(lambda: self.show1())
        self.pushButton_8.clicked[bool].connect(lambda: self.show2())
        self.pushButton_9.clicked[bool].connect(lambda: self.show3())
        self.pushButton_10.clicked[bool].connect(lambda: self.show4())
        self.pushButton_11.clicked[bool].connect(lambda: self.show5())
        self.pushButton_12.clicked[bool].connect(lambda: self.show6())
        self.pushButton_13.clicked[bool].connect(lambda: self.add1())
        self.pushButton_14.clicked[bool].connect(lambda: self.add2())
        self.pushButton_15.clicked[bool].connect(lambda: self.add3())
        self.pushButton_16.clicked[bool].connect(lambda: self.delete())
        self.pushButton_17.clicked[bool].connect(lambda: self.change())
        self.pushButton_m.clicked[bool].connect(lambda: self.show_m())
        #在此将槽函数与对应按钮绑定

    def setupUi(self, MainWindow):
        # 生成登录页面
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(729, 542)
        #设置页面大小

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        #中心窗口布局

        #显示栏
        self.textBrowser = QtWidgets.QTextBrowser(self.centralwidget)#创建显示栏控件
        self.textBrowser.setGeometry(QtCore.QRect(50, 270, 631, 192))#设置位置
        self.textBrowser_m = QtWidgets.QTextBrowser(self.centralwidget)
        self.textBrowser_m.setGeometry(QtCore.QRect(30, 230, 661, 251))

        self.textBrowser.hide()#设置隐藏
        self.textBrowser_m.hide()

        #输入框
        self.qle1=QLineEdit(self.centralwidget)
        self.qle1.setGeometry(200,200,350,30)
        self.qle1.setPlaceholderText("请输入工号")#设置提示词

        self.qle2=QLineEdit(self.centralwidget)
        self.qle2.setGeometry(200,270,350,30)
        self.qle2.setPlaceholderText("请输入密码")
        self.qle2.setEchoMode(QLineEdit.Password)#使输入密码不显示

        self.qle3 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle3.setGeometry(QtCore.QRect(180, 180, 113, 20))
        self.qle3.setPlaceholderText("请输入学号")

        self.qle4 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle4.setGeometry(QtCore.QRect(120, 200, 113, 20))
        self.qle5 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle5.setGeometry(QtCore.QRect(120, 240, 113, 20))
        self.qle6 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle6.setGeometry(QtCore.QRect(120, 280, 113, 20))
        self.qle7 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle7.setGeometry(QtCore.QRect(120, 320, 113, 20))
        self.qle7.setPlaceholderText("YYYY.MM.DD")
        self.qle8 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle8.setGeometry(QtCore.QRect(120, 360, 113, 20))
        self.qle9 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle9.setGeometry(QtCore.QRect(340, 280, 113, 20))
        self.qle10 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle10.setGeometry(QtCore.QRect(340, 320, 113, 20))
        self.qle11 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle11.setPlaceholderText("YYYY.MM.DD")
        self.qle11.setGeometry(QtCore.QRect(340, 360, 113, 20))
        self.qle12 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle12.setGeometry(QtCore.QRect(560, 280, 113, 20))
        self.qle13 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle13.setGeometry(QtCore.QRect(560, 320, 113, 20))
        self.qle14 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle14.setGeometry(QtCore.QRect(560, 360, 113, 20))
        self.qle14.setPlaceholderText("YYYY.MM.DD")
        self.qle15 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle15.setGeometry(QtCore.QRect(330, 250, 113, 20))
        self.qle16 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle16.setGeometry(QtCore.QRect(330, 210, 113, 20))
        self.qle17 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle17.setGeometry(QtCore.QRect(330, 250, 113, 20))
        self.qle18 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle18.setGeometry(QtCore.QRect(330, 290, 113, 20))
        self.qle19 = QtWidgets.QLineEdit(self.centralwidget)
        self.qle19.setGeometry(QtCore.QRect(330, 330, 113, 20))

        self.qle3.hide()
        self.qle4.hide()
        self.qle5.hide()
        self.qle6.hide()
        self.qle7.hide()
        self.qle8.hide()
        self.qle9.hide()
        self.qle10.hide()
        self.qle11.hide()
        self.qle12.hide()
        self.qle13.hide()
        self.qle14.hide()
        self.qle15.hide()
        self.qle16.hide()
        self.qle17.hide()
        self.qle18.hide()
        self.qle19.hide()

        #按钮
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(240, 330, 81, 31))#确认登录按钮
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(410, 330, 81, 31))#忘记密码按钮
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(80, 90, 91, 41))#查询
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(240, 90, 91, 41))#增加
        self.pushButton_5 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_5.setGeometry(QtCore.QRect(400, 90, 91, 41))#删除
        self.pushButton_6 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_6.setGeometry(QtCore.QRect(560, 90, 91, 41))#改变
        self.pushButton_7 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_7.setGeometry(QtCore.QRect(50, 230, 75, 23))#查询基本信息
        self.pushButton_8 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_8.setGeometry(QtCore.QRect(160, 230, 75, 23))#查询专业班级
        self.pushButton_9 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_9.setGeometry(QtCore.QRect(270, 230, 75, 23))#查询课程安排
        self.pushButton_10 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_10.setGeometry(QtCore.QRect(380, 230, 75, 23))#查询奖励情况
        self.pushButton_11 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_11.setGeometry(QtCore.QRect(490, 230, 75, 23))#查询处分情况
        self.pushButton_12 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_12.setGeometry(QtCore.QRect(600, 230, 75, 23))#查询体检情况
        self.pushButton_13 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_13.setGeometry(QtCore.QRect(80, 410, 121, 31))#增加学生基本信息
        self.pushButton_14 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_14.setGeometry(QtCore.QRect(300, 410, 121, 31))#增加学生奖励情况
        self.pushButton_15 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_15.setGeometry(QtCore.QRect(520, 410, 121, 31))#增加学生处分情况
        self.pushButton_16 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_16.setGeometry(QtCore.QRect(290, 310, 121, 31))#确实删除按钮
        self.pushButton_17 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_17.setGeometry(QtCore.QRect(290, 380, 121, 31))#确认更改按钮
        self.pushButton_m = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_m.setGeometry(QtCore.QRect(310, 160, 91, 41))

        self.pushButton_m.hide()
        self.pushButton_3.hide()
        self.pushButton_4.hide()
        self.pushButton_5.hide()
        self.pushButton_6.hide()
        self.pushButton_7.hide()
        self.pushButton_8.hide()
        self.pushButton_9.hide()
        self.pushButton_10.hide()
        self.pushButton_11.hide()
        self.pushButton_12.hide()
        self.pushButton_13.hide()
        self.pushButton_14.hide()
        self.pushButton_15.hide()
        self.pushButton_16.hide()
        self.pushButton_17.hide()

        #标签
            #显示文本
        self.label_m = QtWidgets.QLabel(self.centralwidget)
        self.label_m.setGeometry(QtCore.QRect(200, 60, 321, 71))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.label_m.setFont(font)

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(210, 80, 321, 71))
        font = QtGui.QFont()
        font.setPointSize(24)
        self.label.setFont(font)

        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(140, 200, 51, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_2.setFont(font)

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(140, 270, 51, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_3.setFont(font)

        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(270, 30, 191, 41))
        self.label_4.hide()
        font = QtGui.QFont()
        font.setPointSize(24)
        self.label_4.setFont(font)

        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(30, 140, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_5.setFont(font)

        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(70, 180, 101, 21))

        self.label_8 = QtWidgets.QLabel(self.centralwidget)
        self.label_8.setGeometry(QtCore.QRect(30, 140, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_8.setFont(font)

        self.label_9 = QtWidgets.QLabel(self.centralwidget)
        self.label_9.setGeometry(QtCore.QRect(50, 200, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_9.setFont(font)

        self.label_10 = QtWidgets.QLabel(self.centralwidget)
        self.label_10.setGeometry(QtCore.QRect(50, 240, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_10.setFont(font)

        self.label_11 = QtWidgets.QLabel(self.centralwidget)
        self.label_11.setGeometry(QtCore.QRect(50, 280, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_11.setFont(font)

        self.label_12 = QtWidgets.QLabel(self.centralwidget)
        self.label_12.setGeometry(QtCore.QRect(50, 320, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_12.setFont(font)

        self.label_13 = QtWidgets.QLabel(self.centralwidget)
        self.label_13.setGeometry(QtCore.QRect(50, 360, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_13.setFont(font)

        self.label_14 = QtWidgets.QLabel(self.centralwidget)
        self.label_14.setGeometry(QtCore.QRect(270, 280, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_14.setFont(font)

        self.label_15 = QtWidgets.QLabel(self.centralwidget)
        self.label_15.setGeometry(QtCore.QRect(270, 320, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_15.setFont(font)

        self.label_16 = QtWidgets.QLabel(self.centralwidget)
        self.label_16.setGeometry(QtCore.QRect(270, 360, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_16.setFont(font)

        self.label_17 = QtWidgets.QLabel(self.centralwidget)
        self.label_17.setGeometry(QtCore.QRect(490, 280, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_17.setFont(font)

        self.label_18 = QtWidgets.QLabel(self.centralwidget)
        self.label_18.setGeometry(QtCore.QRect(490, 320, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_18.setFont(font)

        self.label_19 = QtWidgets.QLabel(self.centralwidget)
        self.label_19.setGeometry(QtCore.QRect(490, 360, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_19.setFont(font)

        self.label_20 = QtWidgets.QLabel(self.centralwidget)
        self.label_20.setGeometry(QtCore.QRect(30, 140, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_20.setFont(font)

        self.label_21 = QtWidgets.QLabel(self.centralwidget)
        self.label_21.setGeometry(QtCore.QRect(260, 250, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_21.setFont(font)

        self.label_22 = QtWidgets.QLabel(self.centralwidget)
        self.label_22.setGeometry(QtCore.QRect(30, 140, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label_22.setFont(font)

        self.label_23 = QtWidgets.QLabel(self.centralwidget)
        self.label_23.setGeometry(QtCore.QRect(260, 210, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_23.setFont(font)

        self.label_24 = QtWidgets.QLabel(self.centralwidget)
        self.label_24.setGeometry(QtCore.QRect(260, 250, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_24.setFont(font)

        self.label_25 = QtWidgets.QLabel(self.centralwidget)
        self.label_25.setGeometry(QtCore.QRect(260, 290, 41, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_25.setFont(font)

        self.label_26 = QtWidgets.QLabel(self.centralwidget)
        self.label_26.setGeometry(QtCore.QRect(250, 330, 61, 21))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_26.setFont(font)

            #提示信息
        self.label_e0 = QtWidgets.QLabel(self.centralwidget)
        self.label_e0.setGeometry(QtCore.QRect(235, 390, 321, 71))
        font = QtGui.QFont()#设置字体样式
        font.setPointSize(15)#设置字体大小
        self.label_e0.setFont(font)#应用字体样式

        self.label_e1 = QtWidgets.QLabel(self.centralwidget)
        self.label_e1.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e1.setFont(font)

        self.label_e2 = QtWidgets.QLabel(self.centralwidget)
        self.label_e2.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e2.setFont(font)

        self.label_e2_1 = QtWidgets.QLabel(self.centralwidget)
        self.label_e2_1.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e2_1.setFont(font)

        self.label_e2_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_e2_2.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e2_2.setFont(font)

        self.label_e3 = QtWidgets.QLabel(self.centralwidget)
        self.label_e3.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e3.setFont(font)

        self.label_e4 = QtWidgets.QLabel(self.centralwidget)
        self.label_e4.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e4.setFont(font)

        self.label_e4_1 = QtWidgets.QLabel(self.centralwidget)
        self.label_e4_1.setGeometry(QtCore.QRect(240, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_e4_1.setFont(font)

        self.label_s2 = QtWidgets.QLabel(self.centralwidget)
        self.label_s2.setGeometry(QtCore.QRect(300, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_s2.setFont(font)

        self.label_s3 = QtWidgets.QLabel(self.centralwidget)
        self.label_s3.setGeometry(QtCore.QRect(300, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_s3.setFont(font)

        self.label_s4 = QtWidgets.QLabel(self.centralwidget)
        self.label_s4.setGeometry(QtCore.QRect(300, 460, 261, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.label_s4.setFont(font)

        self.label_m.hide()
        self.label_e0.hide()
        self.label_e1.hide()
        self.label_e2.hide()
        self.label_e2_1.hide()
        self.label_e2_2.hide()
        self.label_e3.hide()
        self.label_e4.hide()
        self.label_e4_1.hide()
        self.label_s2.hide()
        self.label_s3.hide()
        self.label_s4.hide()
        self.label_5.hide()
        self.label_6.hide()
        self.label_8.hide()
        self.label_9.hide()
        self.label_10.hide()
        self.label_11.hide()
        self.label_12.hide()
        self.label_13.hide()
        self.label_14.hide()
        self.label_15.hide()
        self.label_16.hide()
        self.label_17.hide()
        self.label_18.hide()
        self.label_19.hide()
        self.label_20.hide()
        self.label_21.hide()
        self.label_22.hide()
        self.label_23.hide()
        self.label_24.hide()
        self.label_25.hide()
        self.label_26.hide()


        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 729, 23))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.makeSlot()#调用槽函数

    def retranslateUi(self, MainWindow):#显示控件内文字
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label_e0.setText(_translate("MainWindow", "工号或密码输入有误，请重试"))
        self.label.setText(_translate("MainWindow", "学籍管理系统登录界面"))
        self.label_2.setText(_translate("MainWindow", "工号："))
        self.label_3.setText(_translate("MainWindow", "密码："))
        self.label_4.setText(_translate("MainWindow", "学籍管理系统"))
        self.pushButton.setText(_translate("MainWindow", "确认登录"))
        self.pushButton_2.setText(_translate("MainWindow", "忘记密码"))
        self.pushButton_3.setText(_translate("MainWindow", "查询学生信息"))
        self.pushButton_4.setText(_translate("MainWindow", "新增学生信息"))
        self.pushButton_5.setText(_translate("MainWindow", "删除学生学籍"))
        self.pushButton_6.setText(_translate("MainWindow", "更改学生专业"))
        self.label_5.setText(_translate("MainWindow", "查询学生信息："))
        self.label_6.setText(_translate("MainWindow", "请输入学生学号："))
        self.pushButton_7.setText(_translate("MainWindow", "基本信息"))
        self.pushButton_8.setText(_translate("MainWindow", "专业班级"))
        self.pushButton_9.setText(_translate("MainWindow", "课程计划"))
        self.pushButton_10.setText(_translate("MainWindow", "获奖情况"))
        self.pushButton_11.setText(_translate("MainWindow", "处分情况"))
        self.pushButton_12.setText(_translate("MainWindow", "体检情况"))
        self.label_20.setText(_translate("MainWindow", "删除学生学籍："))
        self.label_21.setText(_translate("MainWindow", "学号："))
        self.pushButton_16.setText(_translate("MainWindow", "删除学籍"))
        self.label_e3.setText(_translate("MainWindow", "输入学号有误，请重试"))
        self.label_8.setText(_translate("MainWindow", "增加学生信息："))
        self.label_9.setText(_translate("MainWindow", "学号："))
        self.label_10.setText(_translate("MainWindow", "姓名："))
        self.label_11.setText(_translate("MainWindow", "性别："))
        self.label_12.setText(_translate("MainWindow", "生日："))
        self.label_13.setText(_translate("MainWindow", "籍贯："))
        self.pushButton_13.setText(_translate("MainWindow", "增加学生基本信息"))
        self.label_15.setText(_translate("MainWindow", "获奖："))
        self.label_16.setText(_translate("MainWindow", "日期："))
        self.pushButton_14.setText(_translate("MainWindow", "增加学生获奖情况"))
        self.label_14.setText(_translate("MainWindow", "学号："))
        self.pushButton_15.setText(_translate("MainWindow", "增加学生处分情况"))
        self.label_18.setText(_translate("MainWindow", "处分："))
        self.label_17.setText(_translate("MainWindow", "学号："))
        self.label_19.setText(_translate("MainWindow", "日期："))
        self.label_e1.setText(_translate("MainWindow", "输入学号有误，请重试"))
        self.label_e2.setText(_translate("MainWindow", "输入学号有误，请重试"))
        self.label_s2.setText(_translate("MainWindow", "增加成功"))
        self.label_s3.setText(_translate("MainWindow", "删除成功"))
        self.label_s4.setText(_translate("MainWindow", "增加成功"))
        self.label_22.setText(_translate("MainWindow", "更改学生专业："))
        self.label_23.setText(_translate("MainWindow", "学号："))
        self.label_24.setText(_translate("MainWindow", "专业："))
        self.label_25.setText(_translate("MainWindow", "班级："))
        self.label_26.setText(_translate("MainWindow", "班主任："))
        self.pushButton_17.setText(_translate("MainWindow", "更改专业"))
        self.label_e4.setText(_translate("MainWindow", "输入学号有误，请重试"))
        self.label_e2_1.setText(_translate("MainWindow", "该学号已存在，请重输"))
        self.label_e4_1.setText(_translate("MainWindow", "输入不能为空，请重试"))
        self.label_m.setText(_translate("MainWindow", "学籍管理系统管理审查"))
        self.pushButton_m.setText(_translate("MainWindow", "查看操作日志"))
        self.label_e2_2.setText(_translate("MainWindow", "请正确输入性别"))

#定义切换页面函数
    def flush(self):#刷新函数，切换页面时隐藏控件
        global page
        self.label_e1.hide()
        self.label_e2.hide()
        self.label_e3.hide()
        self.label_e4.hide()
        self.label_e4_1.hide()
        self.label_s2.hide()
        self.label_s3.hide()
        self.label_s4.hide()
        self.label_e2_1.hide()
        self.label_e2_2.hide()
        if page==1:
            self.qle3.hide()
            self.textBrowser.hide()
            self.label_5.hide()
            self.label_6.hide()
            self.pushButton_7.hide()
            self.pushButton_8.hide()
            self.pushButton_9.hide()
            self.pushButton_10.hide()
            self.pushButton_11.hide()
            self.pushButton_12.hide()
        elif page==2:
            self.label_8.hide()
            self.label_9.hide()
            self.label_10.hide()
            self.label_11.hide()
            self.label_12.hide()
            self.label_13.hide()
            self.label_14.hide()
            self.label_15.hide()
            self.label_16.hide()
            self.label_17.hide()
            self.label_18.hide()
            self.label_19.hide()
            self.label_s2.hide()
            self.label_e2.hide()
            self.pushButton_13.hide()
            self.pushButton_14.hide()
            self.pushButton_15.hide()
            self.qle4.hide()
            self.qle5.hide()
            self.qle6.hide()
            self.qle7.hide()
            self.qle8.hide()
            self.qle9.hide()
            self.qle10.hide()
            self.qle11.hide()
            self.qle12.hide()
            self.qle13.hide()
            self.qle14.hide()
        elif page==3:

            self.label_e3.hide()
            self.label_s3.hide()
            self.pushButton_16.hide()
            self.qle15.hide()
            self.label_20.hide()
            self.label_21.hide()
        elif page==4:
            self.label_22.hide()
            self.label_23.hide()
            self.label_24.hide()
            self.label_25.hide()
            self.label_26.hide()
            self.label_e4.hide()
            self.label_s4.hide()
            self.qle16.hide()
            self.qle17.hide()
            self.qle18.hide()
            self.qle19.hide()
            self.pushButton_17.hide()
            self.label_e4.hide()
            self.label_s4.hide()
            self.label_e4_1.hide()
#定义槽函数

    def show_m(self):#查询学生基本信息
        cur_2 = self.connect.cursor()#创建游标
        sql = ("select * from log")#生成sql语句
        cur_2.execute(sql)#向数据库发送sql语句
        key = cur_2.fetchall()#返回查询结果
        for row in key:
            str_m = row[5]
            str_m = str_m.replace(" ","")
            str="操作表：'%s' , 操作类型：'%s' , 操作时间：'%s' , 操作学号：'%s'"%(row[1].strip(),row[2].strip(),row[3],row[4].strip())
            str=str.replace("'","")
            self.textBrowser_m.append(str)
            self.textBrowser_m.append("操作内容："+str_m.strip())
            self.textBrowser_m.append("-----------------------------------------------------------------------------------------------------")


    def show1(self):#查询学生基本信息
        stu_id = self.qle3.text()#从输入框中获取学生学号
        cur_2 = self.connect.cursor()#创建游标
        sql = ("exec p_stu_info '%s'" % stu_id)#生成sql语句
        cur_2.execute(sql)#向数据库发送sql语句
        key = cur_2.fetchone()#返回查询结果
        if key == None:#如果查询结果为空
            self.label_e1.show()#提示错误信息
            self.qle3.clear()#清空输入框，要求重新输入
            self.textBrowser.clear()
            return
        else:
            str = "学号:'%s'   姓名:'%s'   性别:'%s'   生日:'%s'   籍贯:'%s'" % (#查询内容
            key[0].strip(), key[1].strip(), key[2].strip(), key[3], key[4].strip())
            str = str.replace("'", "")#去除引号
            self.textBrowser.setText(str)#显示查询内容
            self.label_e1.hide()#隐藏错误信息

    def show2(self):#查询学生专业班级
        stu_id = self.qle3.text()
        cur_1 = self.connect.cursor()
        sql_1 = ("exec p_stu_info '%s'" % stu_id)
        cur_1.execute(sql_1)
        key_1 = cur_1.fetchone()
        if key_1 == None:#先在Student表中查询是否存在该学生
            self.label_e1.show()#如果不存在，输出学号输入错误提示
            self.qle3.clear()#清空输入框，要求重新输入
            self.textBrowser.clear()
        else:
            cur_2 = self.connect.cursor()
            cur_3 = self.connect.cursor()
            sql_3 = ("select SClass.Class,SClass.Major,SClass.Headmaster from Student,SClass  where Student.Sid=SClass.Sid and Student.Sid='%s' and Major is not null and Class is not null and Headmaster is not null" % stu_id)
            cur_3.execute(sql_3)
            key1 = cur_3.fetchone()

            if key1 == None:#判断其是否为新插入ID

                str_0 = "学号为 '%s' ,姓名为 '%s' 的学生没有专业班级信息" % (key_1[0].strip(), key_1[1].strip())#如果此学生暂未分配专业班级，则显示其没有专业班级
                str_0 = str_0.replace("'", "")
                self.textBrowser.setText(str_0)
                self.label_e1.hide()
                print(1)
            else:
                sql_2 = ("select Sid,Sname,Class,Major,HeadMaster from v_SClass_St where Sid='%s'" % stu_id)
                # 进行查询，在SClass表中查询专业班级情况
                cur_2.execute(sql_2)
                key = cur_2.fetchone()
                str = "学号:'%s'   姓名:'%s'   班级:'%s'   专业:'%s'   班主任:'%s'" % (
                    key[0].strip(), key[1].strip(), key[2].strip(), key[3].strip(), key[4].strip())
                # 显示专业班级
                str = str.replace("'", "")
                self.textBrowser.setText(str)
                self.label_e1.hide()

    def show3(self):#查询课程计划
        self.textBrowser.clear()
        stu_id = self.qle3.text()
        cur_1 = self.connect.cursor()
        sql_1 = ("exec p_stu_info '%s'" % stu_id)
        cur_1.execute(sql_1)
        key_1 = cur_1.fetchone()
        if key_1 == None:
            self.label_e1.show()
            self.qle3.clear()
            self.textBrowser.clear()
        else:
            self.label_e1.hide()
            cur_2 = self.connect.cursor()
            sql = ("select Sid,Sname,Course,Cteacher,Score from v_SC_St where Sid='%s'" % stu_id)
            cur_2.execute(sql)
            key = cur_2.fetchall()
            if len(key)==0:
                str_0 = "学号为 '%s' ,姓名为 '%s' 的学生没有选课信息" % (key_1[0].strip(), key_1[1].strip())
                str_0 = str_0.replace("'", "")
                self.textBrowser.setText(str_0)
            else:
                str_1=''
                str_2='课程名\t课程教师\t分数:'
                for row in key:
                    str_1="学号：'%s'   姓名：'%s'"%(row[0].strip(),row[1].strip())
                    str_1 = str_1.replace("'", "")
                self.textBrowser.setText(str_1)
                self.textBrowser.append(str_2)
                for row in key:
                    str_2 = ''
                    str_2 = "%s\t%s\t%d"%(row[2].strip(),row[3].strip(),row[4])
                    str_2 = str_2.replace("'", "")
                    self.textBrowser.append(str_2)
                self.label_e1.hide()

    def show4(self):#查询获奖情况
        self.textBrowser.clear()
        stu_id = self.qle3.text()
        cur_1=self.connect.cursor()
        sql_1=("exec p_stu_info '%s'" % stu_id)
        cur_1.execute(sql_1)
        key_1=cur_1.fetchone()
        if key_1 == None:
            self.label_e1.show()
            self.qle3.clear()
            self.textBrowser.clear()
        else:
            self.label_e1.hide()
            cur_2 = self.connect.cursor()
            sql = ("select Sid,Sname,Reward,Rdate from v_Sr_St where Sid='%s'" % stu_id)
            cur_2.execute(sql)
            key = cur_2.fetchall()
            if len(key) == 0:
                str_0 = "学号为 '%s' ,姓名为 '%s' 的学生没有获奖情况"%(key_1[0].strip(),key_1[1].strip())
                str_0=str_0.replace("'","")
                self.textBrowser.setText(str_0)
            else:
                str_1 = ''
                str_2 = '奖励\t奖励日期:'
                for row in key:
                    str_1 = "学号：'%s'   姓名：'%s'" % (row[0].strip(), row[1].strip())
                    str_1 = str_1.replace("'", "")
                self.textBrowser.setText(str_1)
                self.textBrowser.append(str_2)
                for row in key:
                    str_2 = ''
                    str_2 = "%s\t%s" % (row[2].strip(), row[3])
                    str_2 = str_2.replace("'", "")
                    self.textBrowser.append(str_2)
                self.label_e1.hide()

    def show5(self):#查询处分情况
        self.textBrowser.clear()
        stu_id = self.qle3.text()
        cur_1 = self.connect.cursor()
        sql_1 = ("exec p_stu_info '%s'" % stu_id)
        cur_1.execute(sql_1)
        key_1 = cur_1.fetchone()
        if key_1 == None:
            self.label_e1.show()
            self.qle3.clear()
            self.textBrowser.clear()
        else:
            self.label_e1.hide()
            cur_2 = self.connect.cursor()
            sql = ("select Sid,Sname,Punishment,Pdate from v_Sp_St where Sid='%s'" % stu_id)
            cur_2.execute(sql)
            key = cur_2.fetchall()
            if len(key) == 0:
                str_0 = "学号为 '%s' ,姓名为 '%s' 的学生没有惩罚情况" % (key_1[0].strip(), key_1[1].strip())
                str_0 = str_0.replace("'", "")
                self.textBrowser.setText(str_0)
            else:
                str_1 = ''
                str_2 = '惩罚\t惩罚日期:'
                for row in key:
                    str_1 = "学号：'%s'   姓名：'%s'" % (row[0].strip(), row[1].strip())
                    str_1 = str_1.replace("'", "")
                self.textBrowser.setText(str_1)
                self.textBrowser.append(str_2)
                for row in key:
                    str_2 = ''
                    str_2 = "%s\t%s" % (row[2].strip(), row[3])
                    str_2 = str_2.replace("'", "")
                    self.textBrowser.append(str_2)
                self.label_e1.hide()

    def show6(self):#查询体检情况
        stu_id = self.qle3.text()
        cur_1 = self.connect.cursor()
        sql_1 = ("exec p_stu_info '%s'" % stu_id)
        cur_1.execute(sql_1)
        key_1 = cur_1.fetchone()
        if key_1 == None:
            self.label_e1.show()
            self.qle3.clear()
            self.textBrowser.clear()
        else:
            self.label_e1.hide()
            cur_2 = self.connect.cursor()
            sql = ("select Student.Sid,Student.Sname,SPhysical.Physical from Student,SPhysical where Student.Sid=SPhysical.Sid and Student.Sid='%s'" % stu_id)
            cur_2.execute(sql)
            key = cur_2.fetchone()
            if key == None:
                str_0 = "学号为 '%s' ,姓名为 '%s' 的学生没有体检信息" % (key_1[0].strip(), key_1[1].strip())
                str_0 = str_0.replace("'", "")
                self.textBrowser.setText(str_0)
            else:
                str = "学号:'%s'      姓名:'%s'      体检情况:'%s'" % (key[0].strip(), key[1].strip(), key[2].strip())
                str = str.replace("'", "")
                self.textBrowser.setText(str)
                self.label_e1.hide()

    def add1(self):#增加学生基本情况
        s_id=self.qle4.text()#读取学号
        s_name=self.qle5.text()#读取姓名
        s_sex=self.qle6.text()#读取性别
        s_birth=self.qle7.text()#读取生日
        s_place=self.qle8.text()#读取籍贯
        cur_1 = self.connect.cursor()
        cur_2 = self.connect.cursor()
        cur_3 = self.connect.cursor()
        if  s_id == '' or s_name=='' or s_sex=='' or s_birth=='' or s_place=='':#输入为空是进行提示
            self.label_e4_1.show()
            self.label_e2.hide()
            self.label_s2.hide()
            self.label_e2_1.hide()
            self.label_e2_2.hide()

        else:
            sql_1=("exec p_stu_info '%s'" % s_id)#检查是否已经存在
            cur_1.execute(sql_1)
            key_1=cur_1.fetchone()
            if key_1 != None:#如果存在，提示冲突
                self.label_e2_1.show()
                self.label_e2.hide()
                self.label_e4_1.hide()
                self.label_s2.hide()
                self.label_e2_2.hide()
                self.qle4.clear()
            else:
                if s_sex != '男' and s_sex != '女':
                    self.label_e2_2.show()
                    self.qle6.clear()
                    self.label_e4_1.hide()
                    self.label_e2.hide()
                    self.label_s2.hide()
                    self.label_e2_1.hide()
                else:
                    sql_2=("insert into Student values('%s','%s','%s','%s','%s')"%(s_id,s_name,s_sex,s_birth,s_place))#插入基本信息
                    sql_3 = ("insert into SClass values ('%s',null,null,null)"%(s_id))#在专业班级表中插入只带学号的项
                    cur_2.execute(sql_2)
                    cur_3.execute(sql_3)
                    self.connect.commit()
                    self.label_e2_1.hide()
                    self.label_e2_2.hide()
                    self.qle4.clear()
                    self.qle5.clear()
                    self.qle6.clear()
                    self.qle7.clear()
                    self.qle8.clear()
                    self.label_e2.hide()
                    self.label_e4_1.hide()
                    self.label_s2.show()

    def add2(self):#新增获奖情况
        s_id = self.qle9.text()
        s_reward = self.qle10.text()
        s_rdate = self.qle11.text()
        cur_1 = self.connect.cursor()
        cur_2 = self.connect.cursor()
        cur_3 = self.connect.cursor()
        self.label_e2_2.hide()
        if s_id == '' or s_reward == '' or s_rdate == '' :
            self.label_e4_1.show()
            self.label_e2.hide()
            self.label_s2.hide()
            self.label_e2_1.hide()
        else:
            sql_1 = ("exec p_stu_info '%s'" % s_id)
            cur_1.execute(sql_1)
            key_1 = cur_1.fetchone()
            if key_1 == None:
                self.qle9.clear()
                self.label_e2.show()
                self.label_e4_1.hide()
                self.label_e2_1.hide()
                self.label_s2.hide()
            else:
                sql_3=("insert  into SReward(Sid,Reward,Rdate) values ('%s','%s','%s')"%(s_id,s_reward,s_rdate))
                cur_3.execute(sql_3)
                self.connect.commit()
                self.qle9.clear()
                self.qle10.clear()
                self.qle11.clear()
                self.label_e2.hide()
                self.label_e2_1.hide()
                self.label_e4_1.hide()
                self.label_s2.show()

    def add3(self):#新增处分情况
        s_id = self.qle12.text()
        s_punishment= self.qle13.text()
        s_pdate = self.qle14.text()
        cur_1 = self.connect.cursor()
        cur_2 = self.connect.cursor()
        cur_3 = self.connect.cursor()
        self.label_e2_2.hide()
        if s_id == '' or s_punishment == '' or s_pdate == '':
            self.label_e4_1.show()
            self.label_e2.hide()
            self.label_s2.hide()
            self.label_e2_1.hide()
        else:
            sql_1 = ("exec p_stu_info '%s'" % s_id)
            cur_1.execute(sql_1)
            key_1 = cur_1.fetchone()
            if key_1 == None:
                self.qle12.clear()
                self.label_e2.show()
                self.label_e4_1.hide()
                self.label_e2_1.hide()
                self.label_s2.hide()
            else:
                sql_3 = ("insert  into Spunishment(Sid,Punishment,Pdate) values('%s' ,'%s','%s')" % (s_id, s_punishment, s_pdate))
                cur_3.execute(sql_3)
                self.connect.commit()
                self.qle12.clear()
                self.qle13.clear()
                self.qle14.clear()
                self.label_e2_1.hide()
                self.label_e2.hide()
                self.label_e4_1.hide()
                self.label_s2.show()

    def delete(self):
        #删除学生学籍
        s_id = self.qle15.text()#读取学号
        cur_1 = self.connect.cursor()#建立游标
        cur_2_2 = self.connect.cursor()
        cur_2_5 = self.connect.cursor()
        cur_2_6 = self.connect.cursor()
        sql_3_1 = ("exec p_stu_info '%s'" % s_id)#查询是否存在该学生
        sql_3_2_2 = ("update SClass set Sid='%s已删除' where Sid='%s'" % (s_id, s_id))
        sql_3_2_5 = ("update Student set Sid='%s已删除' where Sid='%s'" % (s_id, s_id))
        sql_3_2_6 = ("update SPhysical set Sid='%s已删除' where Sid='%s'" % (s_id, s_id))
        cur_1.execute(sql_3_1)
        key = cur_1.fetchone()
        if key == None:
            self.qle15.clear()
            self.label_e3.show()#如果不存在，提示学号输入有误
            self.label_s3.hide()
        else:#执行“删除”操作
            cur_2_5.execute(sql_3_2_5)
            cur_2_2.execute(sql_3_2_2)
            cur_2_6.execute(sql_3_2_6)
            self.qle15.clear()
            self.connect.commit()
            self.label_s3.show()
            self.label_e3.hide()


    def change(self):
        #改变学生专业
        s_id = self.qle16.text()#读取学生学号
        s_major = self.qle17.text()#读取学生专业
        s_class = self.qle18.text()#读取学生班级
        s_classteacher = self.qle19.text()#读取班主任
        cur_1 = self.connect.cursor()
        cur_2 = self.connect.cursor()
        sql_4_1 = ("exec p_stu_info '%s'" % s_id)#查询是否存在该学生
        sql_4_2 = ("update SClass set Major='%s',Class='%s',Headmaster='%s' where Sid='%s'" % (s_major,s_class,s_classteacher,s_id))#对表进行更新操作
        cur_1.execute(sql_4_1)
        key = cur_1.fetchone()
        if  s_id == '' or s_major=='' or s_class=='' or s_classteacher=='':#提示输入不能为空
            self.label_e4_1.show()
            self.label_e4.hide()
            self.label_s4.hide()
        else:
            if key == None:#如果学生不存在，提示学号输入有误
                self.qle16.clear()
                self.label_e4_1.hide()
                self.label_e4.show()
                self.label_s4.hide()
            else:#更新操作
                cur_2.execute(sql_4_2)
                self.connect.commit()
                self.qle16.clear()
                self.qle17.clear()
                self.qle18.clear()
                self.qle19.clear()
                self.label_e4_1.hide()
                self.label_s4.show()
                self.label_e4.hide()

    #页面切换函数
    def data_delete(self):
        self.flush()
        global page
        page = 3
        self.pushButton_16.show()
        self.qle15.show()
        self.label_20.show()
        self.label_21.show()

    def data_change(self):
        self.flush()
        global page
        page = 4
        self.label_22.show()
        self.label_23.show()
        self.label_24.show()
        self.label_25.show()
        self.label_26.show()
        self.qle16.show()
        self.qle17.show()
        self.qle18.show()
        self.qle19.show()
        self.pushButton_17.show()

    def data_add(self):
        self.flush()
        global page
        page = 2
        self.label_8.show()
        self.label_9.show()
        self.label_10.show()
        self.label_11.show()
        self.label_12.show()
        self.label_13.show()
        self.label_14.show()
        self.label_15.show()
        self.label_16.show()
        self.label_17.show()
        self.label_18.show()
        self.label_19.show()
        self.pushButton_13.show()
        self.pushButton_14.show()
        self.pushButton_15.show()
        self.qle4.show()
        self.qle5.show()
        self.qle6.show()
        self.qle7.show()
        self.qle8.show()
        self.qle9.show()
        self.qle10.show()
        self.qle11.show()
        self.qle12.show()
        self.qle13.show()
        self.qle14.show()

    def data_show(self):#点击查询按钮
        self.flush()
        global page
        page = 1

        self.qle3.show()
        self.textBrowser.show()
        self.label_5.show()
        self.label_6.show()
        self.pushButton_7.show()
        self.pushButton_8.show()
        self.pushButton_9.show()
        self.pushButton_10.show()
        self.pushButton_11.show()
        self.pushButton_12.show()

    def log_succesful(self):
        #!!!在这里需要检测工号密码是否与数据库内容匹配，不匹配提示输入有误
        id = self.qle1.text()
        wd = self.qle2.text()
        cur = self.connect.cursor()
        sql_1 = ("select tpw from TR where Tid='%s'" % id)
        cur.execute(sql_1)
        key = cur.fetchone()
        if key == None:
            self.qle1.setText("")
            self.qle2.setText("")
            self.pushButton.hide()
            self.pushButton.show()
            self.label_e0.show()
            return

        else:
            key = key[0].strip()
            if wd != key:
                self.qle1.setText("")
                self.qle2.setText("")
                self.pushButton.hide()
                self.pushButton.show()
                self.label_e0.show()
                return
            else:#匹配成功后删除当前页面控件，并显示下一个页面的新控件
                cur1 = self.connect.cursor()#对用户权限进行检测
                sql_2 = ("select Tpower from TR where Tid='%s'" % id)
                cur1.execute(sql_2)
                key2 = cur1.fetchone()
                key2 = key2[0].strip()
                self.qle1.deleteLater()
                self.qle2.deleteLater()
                self.pushButton.deleteLater()
                self.pushButton_2.deleteLater()
                self.label.deleteLater()
                self.label_2.deleteLater()
                self.label_3.deleteLater()
                self.label_e0.deleteLater()
                if key2[0] == '1':
                    self.pushButton_3.show()
                    self.pushButton_4.show()
                    self.pushButton_5.show()
                    self.pushButton_6.show()
                    self.label_4.show()
                elif key2[0] == '2':
                    self.pushButton_3.show()
                    self.pushButton_4.show()
                    self.label_4.show()
                elif key2[0] == '3':
                    self.pushButton_3.show()
                    self.label_4.show()
                elif key2[0] == '0':
                    self.label_m.show()
                    self.pushButton_m.show()
                    self.textBrowser_m.show()

    def retranslateUi1(self, MainWindow):#创建主页面
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))#命名

class MyWindow(QMainWindow,Ui_MainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.connect=consql()

if __name__ == '__main__':#主函数
    app = QApplication(sys.argv)
    myWin = MyWindow()
    myWin.show()
    sys.exit(app.exec_())