#include <iostream>
#include "head.h"
using namespace std;

int main() 
{
	int a[10],i=0,j;
	Queue s(10);
	for(j=0;j<5;j++,i++)
	{
		s.push(a,i);
	}
	
	for(j=0;j<2;j++)
	{
		s.pop();
	}
	
	for(j=0;j<3;j++,i++)
	{
		s.push(a,i);		
	}
	
	s.pop();
	cout<<s.get_front(a);
	return 0;
}
