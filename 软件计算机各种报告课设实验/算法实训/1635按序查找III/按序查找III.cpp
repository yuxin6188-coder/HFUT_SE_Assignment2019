#include<iostream>
#include<algorithm>
using namespace std;

int main()
{
int N,i;
cin>>N;
int *p = new int[N];
for(i=0;i<N;i++)
{
	cin>>p[i];
} 
sort(p,p+N);
cout<<p[2]<<" "<<p[1]<<" "<<p[0];
return 0;
 }

