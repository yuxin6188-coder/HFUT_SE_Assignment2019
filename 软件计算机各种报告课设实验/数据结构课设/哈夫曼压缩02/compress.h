#ifndef COMPRESS_H
#define COMPRESS_H
#include <QMainWindow>
#include<QMessageBox>
#include<QFile>
#include<QDataStream>
#include<QString>
#include<map>
#include<cmath>
#include<string>
#include<vector>
#include<algorithm>
#include<ctime>
#include<cmath>
#include<iostream>
#include<cstdio>
using namespace std;

struct HF_node
{
    HF_node *l_son,*r_son;
    pair<unsigned char, int>weight;
    string huffpassword;
    bool tag;
};


class compress : public QMainWindow
{
    Q_OBJECT

protected:
    HF_node* MakeHF_node(int i);
    void HuffmanTreeVector_Init();
    void HuffmanTree_Init();
    void huffpassword_Init(HF_node* &root, string& password);
    void DEL(HF_node*& root);
    void BinaryString_Init();
    void weightmap_Init(QFile& in);

public:
    explicit compress(QWidget *parent = nullptr);
    void zip(QString path);
    void unzip(QString path);

private:
    map<unsigned char, int> weightmap;
    map<unsigned char, string>passwordmap;
    string source_string;
    string binary_string;
    vector<HF_node* > container;
    map<string, int> huffpassword;
signals:
    void error();
};

#endif // COMPRESS_H
