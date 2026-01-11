#include "mainwindow.h"
#include "ui_mainwindow.h"
#include "compress.h"

MainWindow::MainWindow(QWidget *parent) :
    QMainWindow(parent),
    ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    setWindowTitle("哈夫曼压缩");

    com=new compress();
}

MainWindow::~MainWindow()
{
    delete ui;
    delete com;
}


void MainWindow::on_pushButton_open_clicked()
{
    path=QFileDialog::getOpenFileName(this,QString("选择文件"));
    ui->lineEdit->setText(path);
}

void MainWindow::on_pushButton_compress_clicked()
{
    com->zip(path);
    ui->lineEdit->clear();
    this->path.clear();
}

void MainWindow::on_pushButton_decompress_clicked()
{
    com->unzip(path);
    ui->lineEdit->clear();
    this->path.clear();
}
