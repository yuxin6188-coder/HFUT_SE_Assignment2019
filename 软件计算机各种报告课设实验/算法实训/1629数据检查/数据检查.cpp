#include<iostream>
using namespace std;

int main()
{
int N,i;
cin>>N;
for(i=0;i<100000;i++)
{
	if(i*i>N)
	{
		cout<<i-1;
		break;
	}
}
		 return 0;
 }

