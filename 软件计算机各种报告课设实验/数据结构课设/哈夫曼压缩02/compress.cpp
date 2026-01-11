#include "compress.h"

int a(string a)
{
    int sum = 0;
    for (int i = 0; i < a.size(); i++)
    {
        if (a[i] == '1')
        {
            int j = pow(2, a.size() - i - 1);
            sum += j;
        }
    }
    return sum;
}

string b(int value)
{
    string a;
    while (value > 0)
    {
        int r = value % 2;
        if (r == 1)a.insert(0, 1, '1');
        else a.insert(0, 1, '0');
        value = value / 2;
    }
    if (a.size() < 8)
    {
        a.insert(0, 8 - a.size(), '0');
    }
    return a;
}

HF_node* compress::MakeHF_node(int i)
{
    HF_node* huffman = new HF_node;
    huffman->weight.first = i;
    huffman->weight.second = weightmap[i];
    huffman->tag = 0;
    huffman->l_son = NULL;
    huffman->r_son = NULL;
    return huffman;
}
bool compare(HF_node* node1, HF_node* node2)
{
    return node1->weight.second < node2->weight.second;
}
 void compress::HuffmanTreeVector_Init()
 {
     for (map<unsigned char, int>::iterator it = weightmap.begin(); it != weightmap.end(); it++)
         {
             HF_node* huffman = MakeHF_node(it->first);
             container.push_back(huffman);
         }
 }

 void compress::HuffmanTree_Init()
 {
     while (container.size() != 1)
         {
             sort(container.begin(), container.end(), compare);
             int sum = container[0]->weight.second + container[1]->weight.second;
             HF_node* newhuffman = new HF_node;
             newhuffman->weight.second = sum;
             newhuffman->weight.first = 0;
             newhuffman->tag = 1;
             newhuffman->l_son = container[0];
             newhuffman->r_son = container[1];
             container.erase(container.begin());
             container.erase(container.begin());
             container.push_back(newhuffman);
         }
 }

 void compress::huffpassword_Init(HF_node* &root, string& password)
 {
     if (root != NULL && !root->tag)
         {
             root->huffpassword = password;
             passwordmap[root->weight.first] = password;
         }
         if (root->l_son != NULL)
         {
             huffpassword_Init(root->l_son, password += "0");
             password.pop_back();
         }
         if (root->r_son != NULL)
         {
             huffpassword_Init(root->r_son, password+="1");
             password.pop_back();
         }
 }





compress::compress(QWidget *parent) : QMainWindow(parent)
{

}


void compress::DEL(HF_node*& root)
{
    if(root==NULL) return;
    DEL(root->l_son);
    DEL(root->r_son);
    delete root;
}

void compress:: BinaryString_Init()
{
    for (int i = 0; i < source_string.size(); i++)
    {
        binary_string+= passwordmap[source_string[i]];
    }
}

void compress::weightmap_Init(QFile& in)
{
        QByteArray a;
        while (!in.atEnd())
        {
            a=in.read(1024);
            string b=a.toStdString();
            for(int i=0;i<b.size();i++)
            {
                unsigned char ch=b[i];
                source_string += ch;
                weightmap[ch]++;
            }
        }
}



 void compress::zip(QString path)
 {
     clock_t begin=clock();
     QFile openfile(path);
     if(!openfile.open(QIODevice::ReadOnly))
     {
         QMessageBox::information(NULL,QString("警告"),QString("文件打开失败"));

         emit error();
         return;
     }
     weightmap_Init(openfile);
     HuffmanTreeVector_Init();
     HuffmanTree_Init();
     string empty="";
     huffpassword_Init(container[0],empty);
     BinaryString_Init();
     path+=".h_zip";
     openfile.close();
     QFile savefile(path);
     savefile.open(QIODevice::WriteOnly);
     QDataStream out(&savefile);
     int size = passwordmap.size();
         if (size == 256) size = 0;
         int length = 0;
         out<<size;
         length++;
         double k=1;
         for (map<unsigned char, string>::iterator it = passwordmap.begin(); it != passwordmap.end(); it++)
         {
             int first = it->first;
             out<<first;
             length++;
             string second = it->second;
             int size = second.size();
             out<<size;
             length++;
             int n = 8 - second.size() % 8;
             if (n)
             {
                 second.append(n, '0');
             }
             for (int i = 0; i < second.size(); i += 8)
             {
                 string k = second.substr(i, 8);
                 int temp = a(k);
                 unsigned char ch = temp;
                 out<<ch;
                 length++;
             }
         }
         int n = 8 - binary_string.size() % 8;
         if (n)
         {
             binary_string.append(n, '0');
         }
         length++;
         int totalbitsize = binary_string.size() / 8;
         for (int i = 0; i < binary_string.size(); i += 8)
         {
             string k = binary_string.substr(i, 8);
             int temp = a(k);
             unsigned char ch = temp;
             out<<ch;
             length++;
         }
         unsigned char temp=n;
         out<<temp;
         length++;
         int newlength=savefile.size();
         savefile.close();
         clock_t end=clock();
         QString tip("压缩比为：");
         tip+=QString::number(double(newlength * 100) / source_string.size());
         tip+="% 压缩耗时为：";
         tip+=QString::number(double(end-begin)/CLOCKS_PER_SEC);
         tip+="秒";
         QMessageBox::about(this,"压缩说明",tip);
         weightmap.clear();
         passwordmap.clear();
         source_string.clear();
         binary_string.clear();
         DEL(container[0]);
         container.clear();
 }

 void compress::unzip(QString path)
 {
     clock_t begin=clock();
     if(path.right(6)!=".h_zip")
     {
         emit error();
         return;
     }
     QFile openfile(path);
     if(!openfile.open(QIODevice::ReadOnly))
     {
         QMessageBox::information(NULL,QString("警告"),QString("打开失败"));
         emit error();
         return;
     }
     QDataStream in(&openfile);
     int zipmapsize;
     in>>zipmapsize;
         if (zipmapsize == 0) zipmapsize = 256;
         for (int i = 1; i <= zipmapsize; i++)
         {
             int zipkey;
             in>>zipkey;
             int valuelength;
             in>>valuelength;
             string valuestring;
             for (int i = 1; i <= valuelength / 8 + 1; i++)
             {
                unsigned char ch;
                in>>ch;
                int zipvalue=ch;
                 valuestring += b(zipvalue);
             }
             valuestring.erase(valuelength, valuestring.size() - valuelength + 1);
             huffpassword[valuestring] = zipkey;
         }
         string zipstring;
         while (!in.atEnd())
         {
             unsigned char ch;
             in>>ch;
             int bit=ch;
             zipstring += b(bit);
         }
         int zerosize = a(zipstring.substr(zipstring.size() - 8));
         zipstring.erase(zipstring.size() - zerosize - 8, zerosize + 8);
         openfile.close();
         path.chop(11);
         path.insert(path.lastIndexOf('.'),"(New)");
         QFile savefile(path);
         savefile.open(QIODevice::WriteOnly);
         string str;
         for (int i = 0; i < zipstring.size(); i++)
         {
             str += zipstring[i];
             map<string, int>::iterator it = huffpassword.find(str);
             if (it != huffpassword.end())
             {
                 unsigned char temp=it->second;
                 savefile.write(reinterpret_cast<char*>(&temp),1);
                 str.clear();
             }
         }
         savefile.close();
         clock_t end=clock();
         QString tip="解压耗时为:";
         tip+=QString::number(double(end-begin)/CLOCKS_PER_SEC);
         tip+="秒";
         QMessageBox::about(this,"解压说明",tip);
         huffpassword.clear();
 }
