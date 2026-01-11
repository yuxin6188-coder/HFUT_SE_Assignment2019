#ifndef MAINWINDOW_H
#define MAINWINDOW_H

#include <QMainWindow>
#include"compress.h"
#include<QFileDialog>
#include<QMenu>
#include<QAction>


namespace Ui {
class MainWindow;
}

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    explicit MainWindow(QWidget *parent = 0);
    ~MainWindow();
    void clear();
private slots:
    void on_pushButton_open_clicked();

    void on_pushButton_compress_clicked();

    void on_pushButton_decompress_clicked();

private:
    Ui::MainWindow *ui;
    compress* com;
    QString path;
};

#endif // MAINWINDOW_H
