
#include<iostream>
#include<string>
#include<stack>
#define M 5	//非终结符数
#define N 8	//终结符数
 
using namespace std;
 
stack<char> analyse;
char Vn[M] = { 'E', 'G', 'T', 'S', 'F' };
char Vt[N] = { 'i', '+', '-', '*', '/', '(', ')', '#' };
string L[M][N] = {
	{ "TG", "ERROR", "ERROR", "ERROR", "ERROR", "TG", "ERROR", "ERROR" },
	{ "ERROR", "+TG", "-TG", "ERROR", "ERROR", "ERROR", "NULL", "NULL" },
	{ "FS", "ERROR", "ERROR", "ERROR", "ERROR", "FS", "ERROR", "ERROR" },
	{ "ERROR", "NULL", "NULL", "*FS", "/FS", "ERROR", "NULL", "NULL" },
	{ "i", "ERROR", "ERROR", "ERROR", "ERROR", "(i)", "ERROR", "ERROR" }
};
 
void outstack()
{
	//定义一个栈暂存数据
	stack<char> temp;
	//存放
	int l = analyse.size();
	for (int i = 0; i < l; i++)
	{
		char a = analyse.top();
		analyse.pop();
		temp.push(a);
	}
	//放回输出
	l = temp.size();
	for (int i = 0; i < l; i++)
	{
		char a = temp.top();
		temp.pop();
		analyse.push(a);
		cout << a;
	}
}
 
void outinput(string s, int n)
{
	for (; n < s.length(); n++)
		cout << s[n];
}
 
void LL_1(string input)
{
	//压入#和开始符
	analyse.push('#');
	analyse.push(Vn[0]);
	//
	cout << "步骤" << "\t剩余分析栈" << "\t剩余输入串" << "\t所用产生式" << "\t动作" << endl;
	cout << '0' << "\t";
	outstack();
	cout << "\t\t" << input;
	cout << "\t\t\t\t" << "初始化" << endl;
 
	int i = 0;
	for (int j = 1; i < input.length(); j++)
	{
		//取出栈顶
		char v = analyse.top();
		analyse.pop();
		//判断是否匹配
		if (v == input[i])
		{
			cout << j << "\t";
			outstack();
			cout << "\t\t";
			outinput(input, i);
			cout << "\t\t" << input[i] << "匹配" << "\t\tPOP" << endl;
			i++;
			continue;
		}
		else
		{
			int m, n;
			m = -1;
			//未匹配时,判断栈弹出的字符是否为非终结符
			for (int j = 0; j < M; j++)
			{
				if (v == Vn[j])
				{
					m = j;
					break;
				}
 
			}
			if (m == -1)
			{
				cout << "fzjf";
				cout << "第" << i << "个字符" << input[i] << "匹配错误" << endl;
				cout << input << "为非法符号串" << endl;
				break;
			}
			//栈弹出的字符为非终结符
			for (int j = 0; j < N; j++)
			{
				if (input[i] == Vt[j])
				{
					n = j;
					break;
				}
			}
			//匹配情况
			if (L[m][n] == "ERROR")
			{
				cout << "第" << i << "个字符" << input[i] << "匹配错误" << endl;
				cout << input << "为非法符号串" << endl;
				break;
			}
			if (L[m][n] == "NULL")
			{
				cout << j << "\t";
				outstack();
				cout << "\t\t";
				outinput(input, i);
				cout << "\t\t\t\t" << v << "->" << "ε" << endl;
				continue;
			}
			else
			{
				//
				string t = "";
				for (int j = L[m][n].length() - 1; j >= 0; j--)
				{
					t += L[m][n][j];
					analyse.push(L[m][n][j]);
				}
				cout << j << "\t";
				outstack();
				cout << "\t\t";
				outinput(input, i);
				cout << "\t\t" << v << "->" << L[m][n];
				cout << "\t\tPOP,PUSH(" << t << ")";
			}
		}
		cout << endl;
	}
	if(i == input.length())
		cout << input << "为合法符号串" << endl;
}
 
int main()
{
	cout << "输入一以#结束的符号串(包括+—*/（）i#)：";
	string in;
	cin >> in;
	cout << "匹配过程如下" << endl;
	LL_1(in);
	system("pause");
}

