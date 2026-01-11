#include <iostream>
#include "head.h"
using namespace std;

Queue::Queue(int x)
{
	maxlen = x;
	count = front = rear = 0;
}

bool Queue::empty()
{
	if ( count == 0 )       
		return true;
	else          
		return false;
}

bool Queue::full()
{
	if ( count == maxlen - 1) 
		return 	true;
    else 
		return false; 
}

int Queue::get_front(int *p)
{
	if ( empty() ) 
		cout<<"未发现元素";
    else
    	return p[ (front + 1) % maxlen ];
}
	
void Queue::push(int *p,int x)
{
    if ( full() ) 
		cout<<"已满";
	else
	{
	rear = ( rear + 1 ) % maxlen;
    p[rear] = x;
    count ++;
	}
}

void Queue::pop()
{
	if ( empty() ) 
		cout<<"未发现元素"; 
	else
		front = ( front + 1) % maxlen;
    	count --;
}











