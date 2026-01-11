#include<iostream>
using namespace std;

int main()
{
char a[200]="/0";
int i,j,k,temp;
k=1;
for(i=0;i<200;i++)
{
	cin>>a[i];
	if(a[i]==46)
	{
		temp = i;
		break;
	}
}
for(i=0,j=temp-1;i<temp/2+1;i++,j--)
{
	if(a[i]!=a[j])
	{
		cout<<"NO";
		k=0;
		break;
	}
}
if(k)
{
	cout<<"YES";
}

		 return 0;
 }

