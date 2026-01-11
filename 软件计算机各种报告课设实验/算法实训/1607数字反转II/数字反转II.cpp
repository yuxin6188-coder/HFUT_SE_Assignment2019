#include<iostream>
using namespace std;

int main()
{
int N,f,temp;
cin>>N;
temp = 0;
f=0;
if(N<0)
{
	N=N*(-1);
	f=1;	
 } 

while(N>0)
{
	temp = 10*temp + (N%10);
	N=N/10;
}
if(f)
{
	temp = temp*(-1);
}
cout<<temp;
return 0;
 }

