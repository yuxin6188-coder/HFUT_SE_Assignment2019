#include<iostream>
using namespace std;

int main()
{
		int x,i,j,sum;
		sum = 0;
		cin>>x;
		int *p = new int [x];
		for (i=0;i<x;i++)
		{
			cin>>p[i];
		}
				for (j=0;j<x;j++)
		{
			sum = sum+p[j];
		}
		cout<<sum/x;
		 return 0;
 }

