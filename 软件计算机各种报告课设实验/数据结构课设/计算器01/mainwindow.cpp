#include "mainwindow.h"
#include "ui_mainwindow.h"
#include <QPushButton>
#include <QString>
#include <QDebug>
#include <QMessageBox>
MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    setWindowTitle("简陋计算器");
    this->setFixedSize(390,330);
}
void MainWindow::work()
{
    ss+="#";
    st2.push('#');
    int len=ss.length();
    for( int i=0;i<len;i++)
    {
        int j=0;
        if(QChar(ss.at(i))>='0'&&QChar(ss.at(i))<='9')  //数字直接入栈
        {

            for(j=i;j<len;j++)
            {
                if(QChar(ss.at(j))<'0'||QChar(ss.at(j))>'9') break;
            }

            QString y = ss.mid(i, j-i);qDebug()<<y;
            double x=y.toDouble();

            st1.push(x);
            i=j-1;
        }
        else               //符号需要经过计算后决定后续操作
        {
            if(ss.at(i)==')'&&(ss.at(i+1))>='0'&&(ss.at(i+1)<='9'))
            {
                 QMessageBox::warning(this,"warning","非法操作");
                 return;
            }
            sign(i);
        }
    }
    double x = st1.top();
    QString sss=QString::number(x);
    ui->textEdit->textCursor().insertText(sss);
}
void MainWindow::on_pushButton_0_clicked()//设定按键功能
{
    ss.append("0");
    ui->textEdit->textCursor().insertText("0");
}

void MainWindow::on_pushButton_1_clicked()
{
    ss.append("1");
    ui->textEdit->textCursor().insertText("1");
}

void MainWindow::on_pushButton_2_clicked()
{
    ss.append("2");
    ui->textEdit->textCursor().insertText("2");
}

void MainWindow::on_pushButton_3_clicked()
{
    ss.append("3");
    ui->textEdit->textCursor().insertText("3");
}

void MainWindow::on_pushButton_4_clicked()
{
    ss.append("4");
    ui->textEdit->textCursor().insertText("4");
}

void MainWindow::on_pushButton_5_clicked()
{
    ss.append("5");
    ui->textEdit->textCursor().insertText("5");
}

void MainWindow::on_pushButton_6_clicked()
{
    ss.append("6");
    ui->textEdit->textCursor().insertText("6");
}

void MainWindow::on_pushButton_7_clicked()
{
    ss.append("7");
    ui->textEdit->textCursor().insertText("7");
}

void MainWindow::on_pushButton_8_clicked()
{
    ss.append("8");
    ui->textEdit->textCursor().insertText("8");
}

void MainWindow::on_pushButton_9_clicked()
{
    ss.append("9");
    ui->textEdit->textCursor().insertText("9");
}
void MainWindow::on_pushButton_or_clicked()
{
    ss.append("|");
    ui->textEdit->textCursor().insertText("||");
}

void MainWindow::on_pushButton_and_clicked()
{
    ss.append("&");
    ui->textEdit->textCursor().insertText("&&");
}

void MainWindow::on_pushButton_no_clicked()
{
    ss.append("!");
    ui->textEdit->textCursor().insertText("!");
}
void MainWindow::on_pushButton_add_clicked()
{
    ss.append("+");
    ui->textEdit->textCursor().insertText("+");
}

void MainWindow::on_pushButton_minus_clicked()
{
    ss.append("-");
    ui->textEdit->textCursor().insertText("-");
}

void MainWindow::on_pushButton_mul_clicked()
{
    ss.append("*");
    ui->textEdit->textCursor().insertText("×");
}

void MainWindow::on_pushButton_div_clicked()
{
    ss.append("/");
    ui->textEdit->textCursor().insertText("÷");
}
void MainWindow::on_pushButton_left_clicked()
{
    ss.append("(");
    ui->textEdit->textCursor().insertText("(");
}
MainWindow::~MainWindow()
{
    delete ui;
}

void MainWindow::sign(int i)
{
    QChar c1=st2.top();//获取栈顶符号
    QChar c2=ss[i];
            qDebug()<<ss[i];//比较获取符号优先级
    int p1=0,p2=0;//优先级比较
    if(c1=='#') p1=0;
    if(c1=='('||c1==')') p1=1;
    if(c1=='|') p1=2;
    if(c1=='&') p1=3;
    if(c1=='+'||c1=='-') p1=4;
    if(c1=='*'||c1=='/') p1=5;
    if(c1=='!') p1=6;

    if(c2=='#') p2=0;
    if(c2=='('||c2==')') p2=1;
    if(c2=='|') p2=2;
    if(c2=='&') p2=3;
    if(c2=='+'||c2=='-') p2=4;
    if(c2=='*'||c2=='/') p2=5;
    if(c2=='!') p2=6;

    if((p2>p1)||(c2=='('))
    {
        st2.push(c2);
    }
    else
    {
        if(c1=='('&&c2==')')//消除情况
        {
            st2.pop();
        }
        else
        if(c1=='#'&&c2=='#')//消除情况
        {
            st2.pop();

        }
        else
        if(c1=='!')//运算规则
        {
            double x=st1.top();
            st1.pop();
            if(x==0.0) st1.push(1);
            else st1.push(0);

            st2.pop();
            sign(i);
        }
        else//运算规则
        {
            double x=st1.top(); st1.pop();
            double y=st1.top(); st1.pop();
            if(c1=='|')st1.push(y||x);
            else if(c1=='&')st1.push(y&&x);
            else if(c1=='+')st1.push(y+x);
            else if(c1=='-')st1.push(y-x);
            else if(c1=='*')st1.push(y*x);
            else if(c1=='/')
                {
                    if(x==0)
                    {
                        QMessageBox::warning(this,"warning","非法操作");
                        st1.push(y/x);
                        return;
                     }
                     else
                        st1.push(y/x);
                }
            st2.pop();
            sign(i);
        }
    }
}


void MainWindow::on_pushButton_right_clicked()
{
    ss.append(")");
    ui->textEdit->textCursor().insertText(")");
}

void MainWindow::on_pushButton_clear_clicked()
{
    ss.clear();
    st1.clear();
    st2.clear();
    ui->textEdit->setText(ss);
}

void MainWindow::on_pushButton_equal_clicked()
{

    if(ss=="")
    {
        QMessageBox::warning(this,"warning","非法操作");
    }
    else
    {
        ui->textEdit->textCursor().insertText("=");
        work();
    }

}
