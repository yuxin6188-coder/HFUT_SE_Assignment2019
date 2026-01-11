#include <iostream> 
#include<stdlib.h>
#define maxlen 100
using namespace std;
enum error_code {success,overflow,underflow};
template<typename T>
struct node
{
	T data;
	node<T>* next;
};
template<typename T>
class Stack
{
	public:
        Stack();
        ~Stack(){while(!empty()) pop();}; 
        bool empty()const;
        bool full() const;
	    T get_top() const;
		error_code push(const T x);
		error_code pop();
        int getsize()const;
    private:
        int count;
        node<T>* top;
};
template<typename T>
Stack<T>::Stack()
{
	count = 0;
	top=NULL;
}
template<typename T>
bool Stack<T>::empty()const
{
	return count == 0;
}
template<typename T>
bool Stack<T>::full()const
{
	return count == maxlen;
}
template<typename T>
T Stack<T>::get_top()const
{
	if (empty()) 
	{
		cout<<"栈空！"; 
		exit(-1);
	}
	return top->data;
}
template<typename T>
error_code Stack<T>::push(const T x)
{
	if (full()) return overflow;
	node<T>* s=new node<T>;
	s->data=x;
	s->next=top;
	top=s;
	count++;
	return success;
}
template<typename T>
error_code Stack<T>::pop()
{
	if (empty()) return underflow;
	node<T>* u=new node<T>;
	u=top;
	top=top->next;
	delete u;
	count--;
	return success;
}
template<typename T>
int Stack<T>::getsize()const
{
	return count;
}
char bijiao(char a,char b)
{
	char r;
	switch(b)
	{
		case'+':
		case'-':
			if(a=='('||a=='#')
				r='<';
			else r='>';
			break;
		case'/':
		case'*':
			if(a=='*'||a=='/'||a==')')
				r='>';
			else r='<';
			break;
		case'(':
			if(a==')')
			{
				cout<<"括号匹配错误！"<<endl;
				exit(-1);	
			}
			else r='<';
			break;
		case')':
			if(a=='(')
				r='=';
			else if(a=='#')
			{
				cout<<"没有左括号！"<<endl;
				exit(-1);
			}
			else r='>';
			break;
		case'#':
			if(a=='#')
				r='=';
			else if(a=='(')
			{
				cout<<"没有右括号！"<<endl;
				exit(-1);
			}
			else r='>';
			break;	 
	}
	return r;
}
double jisuan(double a,char m,double b)
{
	double zhi;
	switch(m)
	{
		case'+':
			zhi=a+b;
			break;
		case'-':
			zhi=a-b;
			break;
		case'*':
			zhi=a*b;
			break;
		case'/':
			if(b=='0')
				cout<<"除数不能为0！"<<endl;
			else zhi=a/b;
			break; 
	}
	return zhi;
}
int main() 
{
	Stack<double> doublestack;
	Stack<char> charstack;
	char ch;
	cout<<"请输入表达式并以#结束！"<<endl;
	cin>>ch;
	char num[100];
	int numl=0,i=0;
	charstack.push('#');
	doublestack.push(0);
	while(!((ch=='#')&&(charstack.get_top()=='#')))
	{
		if(ch>='0'&&ch<='9')
		{
			while(ch>='0'&&ch<='9')
			{
				num[i]=ch;
				i++;
				cin>>ch;
			}
			for(int k=0;k<i;k++)
				numl=numl*10+(num[k]-'0');
			doublestack.push(numl);
			numl=0;
			i=0;
		}
		else switch(bijiao(charstack.get_top(),ch))
		{
			case'<':
				charstack.push(ch);
				cin>>ch;
				break;
			case'=':
				charstack.pop();
				cin>>ch;
				break;
			case'>':
				char m=charstack.get_top();
				charstack.pop();
				double a=doublestack.get_top();
				doublestack.pop();
				double b=doublestack.get_top();
				doublestack.pop();
				doublestack.push(jisuan(b,m,a));
				break;
		}
	}
	cout<<"表达式的值为：  "<<doublestack.get_top()<<endl;
	
	return 0;
}
