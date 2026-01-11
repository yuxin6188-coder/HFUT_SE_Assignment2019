#include<iostream>
#include<ctime>
#include<cstdlib>
using namespace std;
int main()
{
	clock_t begin_time, end_clock;
	srand(time(0));
	int a[500000];
	for(int i=0;i<500000;i++)
	{
	a[i]=rand()%1000000;
	cout <<a[i]<<" ";
   }
	int j,temp;
	cout<<"排序为："<<endl;
	begin_time = clock();
	for(j=0;j<499999;j++)
		for(int k=0;k<499999-j;k++) 
			if(a[k]>a[k+1])
			{
				temp=a[k];
				a[k]=a[k+1];
				a[k+1]=temp; 
			}
	end_clock = clock();
	for(int k=0,i=1;k<500000;k++,i++) 
	cout<<a[k]<<"  ";
	cout<<endl;
	cout << "排序时间是：" << static_cast<double>(end_clock - begin_time) / CLOCKS_PER_SEC << "s" << endl;
	return 0;
} 
