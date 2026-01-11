#include<iostream>
using namespace std;

int main()
{
char a[200]="/0";
int i;
cin>>a;


for(i=0;i<200;i++)
{
	if(a[i]>='A'&&a[i]<='Z')
	{
		a[i] = a[i]+('a'-'A');
	}
	if(a[i]==0)
	{
		break;
	}
}

cout<<a;
		 return 0;
 }

