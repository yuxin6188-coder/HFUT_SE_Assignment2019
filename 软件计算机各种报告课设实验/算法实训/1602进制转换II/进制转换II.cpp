#include<iostream>
#include<string.h>
#include<stdlib.h>
#include<stdio.h>
using namespace std;

int main()
{
	int i;
string a;
//char a[200];
char *stop;
cin>>a;
char *p = new char[a.length()];
for(i=0;i<a.length();i++)
{
	p[i]=a[i];
}
int b=strtol(p, &stop, 2);
cout<<b;
		 return 0;
}

