#include<iostream>
using namespace std;

int main()
{
int x,N,y,i;
y=0;
cin>>x>>N;
int *p = new int[x];
for(i=0;i<x;i++)
{
	cin>>p[i];
}

for(i=0;i<x;i++)
{
	if(N == p[i])
	{
		y++;
	}
}
cout<<y;
		 return 0;
 }

