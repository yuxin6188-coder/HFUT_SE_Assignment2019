#include<iostream>
#include<string.h>
using namespace std;

int main()
{
	int i,k,temp;
string a,b;
cin>>a;

for(i=0;i<a.length();i++)
{
	if(a[i]=='0')
	{
		b[3*i]='0'; 
		b[3*i+1]='0';
		b[3*i+2]='0';
	}
	else if(a[i]=='1')
	{
		b[3*i]='0'; 
		b[3*i+1]='0';
		b[3*i+2]='1';
	}
		else if(a[i]=='2')
	{
		b[3*i]='0'; 
		b[3*i+1]='1';
		b[3*i+2]='0';
	}
		else if(a[i]=='3')
	{
		b[3*i]='0'; 
		b[3*i+1]='1';
		b[3*i+2]='1';
	}
		else if(a[i]=='4')
	{
		b[3*i]='1'; 
		b[3*i+1]='0';
		b[3*i+2]='0';
	}
		else if(a[i]=='5')
	{
		b[3*i]='1'; 
		b[3*i+1]='0';
		b[3*i+2]='1';
	}
		else if(a[i]=='6')
	{
		b[3*i]='1'; 
		b[3*i+1]='1';
		b[3*i+2]='0';
	}
		else if(a[i]=='7')
	{
		b[3*i]='1'; 
		b[3*i+1]='1';
		b[3*i+2]='1';
	}
}


for(i=0;i<3*a.length();i++)
{
	if(b[i]=='1')
	{
		temp = i;
		break; 
	}
}


for(i=temp;i<3*a.length();i++)
{
cout<<b[i];
}

		 return 0;
}

