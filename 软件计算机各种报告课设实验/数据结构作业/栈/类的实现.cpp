#include <iostream>
#include "head.h"
using namespace std;

Stack::Stack(int x)
{
	maxlen = x;
	count = 0;
}

bool Stack::empty()
{
	if ( count == 0 )       
		return true;
	else          
		return false;
}

bool Stack::full()
{
	if ( count == maxlen ) 
		return 	true;
    else 
		return false; 
}

int Stack::get_top(int *p)
{
	if ( empty() ) 
		cout<<"未发现元素";
    else
    	return p[count - 1];
}
	
void Stack::push(int *p,int x)
{
    if ( full() ) 
		cout<<"已满";
	else
	{
    p[count] = x;
    count ++;
	}
}

void Stack::pop()
{
	if ( empty() ) 
		cout<<"未发现元素"; 
	else
    	count --;
}











