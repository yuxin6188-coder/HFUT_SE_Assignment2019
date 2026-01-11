#include<iostream>
#include"1.h"
using namespace std;
stack::stack(int x)
{
	maxlen = x;
	count = 0;
}
bool stack::empty()const
{
	if(count==0)
	return true;
	else
	return false;
}
bool stack::full()const
{
	if(count==maxlen)
	return true;
    else
	return false;     
}
int stack::get_top(int *p)const
{
	if ( empty() ) 
		cout<<"Пе";
    else
    	return p[count - 1];
}
void stack::push(int *p,int x)
{
    if ( full() ) 
		cout<<"Тњ";
	else
	{
    p[count] = x;
    count ++;
	}
}
void stack::pop()
{
	if ( empty() ) 
		cout<<"Пе"; 
	else
    	count --;
}
