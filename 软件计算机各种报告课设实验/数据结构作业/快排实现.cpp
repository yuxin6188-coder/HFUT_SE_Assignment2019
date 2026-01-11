#include<iostream>
#include<stdlib.h>
#include<time.h>
using namespace std;
void kuaipai(int a[],int left,int right)
{
	int temp,base=a[left];
	int i=left+1,j=right;
	if(left>=right)
		return;
	while(i<=j)
	{
		while(a[j]>base&&i<=j)
			j--;
		while(a[i]<base&&i<=j)
			i++;
		if(i>=j)
			break;
		temp=a[i];
		a[i]=a[j];
		a[j]=temp;
		i++,j--;
	}
	a[left]=a[j];
	a[j]=base;
	kuaipai(a,left,j-1);
	kuaipai(a,i,right);	
}
int main()
{
	clock_t begin_time, end_clock;
	
	int i,a[500000];	
	for(i=0;i<500000;i++)
		{
			a[i]=rand();
		}
    begin_time = clock();
	kuaipai(a,0,499999);
	end_clock = clock();
//	cout<<endl<<endl<<endl<<"排序后为： "; 
	
	
	cout<<endl<<"排序时间为： "<<static_cast<double>(end_clock - begin_time) / CLOCKS_PER_SEC*1000 << "ms" << endl; 
	return 0;
} 
