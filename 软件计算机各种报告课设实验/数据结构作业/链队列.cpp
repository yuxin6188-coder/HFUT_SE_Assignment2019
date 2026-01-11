#include<iostream>
#include<iomanip>
using namespace std; 
#define maxlen 500
enum error_code {succese,overflow,underflow};
template<typename T>
struct node
{
	T data;
	node<T>* next;
};
template<typename T>
class Queue
{
public:
    Queue();
    ~Queue(); 
    bool empty()const;
    bool full() const;
    error_code get_front(T& x)const;
    error_code append(const T x);
    error_code serve();
private:
    int count;
    node<T>* front,*rear;
};
template<typename T>
Queue<T>::Queue()
{
    count = 0;  
    front=new node<T>;
    rear=front;
    front->next=NULL;
}
template<typename T>
Queue<T>::~Queue()
{
	while(!empty())
		serve();
	delete front;
}
template<typename T>
bool Queue<T>::empty()const
{
    return count == 0;
}
template<typename T>
bool Queue<T>::full()const
{
    return false;
}
template<typename T>
error_code Queue<T>::get_front(T& x)const
{
    if (empty())      
        return underflow;
    x = front->next->data;
    return succese;
}
template<typename T>
error_code Queue<T>::append(const T x)
{
    if (full())    
        return overflow;
    node<T>* s=new node<T>;
    s->data=x;
    s->next=NULL;
    rear->next=s;
    rear=s;
    count++;
    return succese;
}
template<typename T>
error_code   Queue<T>::serve()
{
    if (empty())   
        return underflow;
	node<T>* u=front->next;        
    front->next=front->next->next;
    delete u;
    count--;
    if(front->next==NULL) 
    	rear=front;
    return  succese;
}
int main()
{
	Queue<int> queue;
	int n,num1,num2; 
	cout<<"请输入需要打印杨辉三角的行数： ";
	cin>>n;
	for(int i=0;i<n-1;i++)
		cout<<"  ";
	cout<<setw(4)<<1<<endl;
	queue.append(1);
	for(int i=2;i<=n;i++)
	{
		num1=0;
		for(int m=0;m<n-i;m++)
			cout<<"  ";
		for(int j=1;j<i;j++)
		{
			queue.get_front(num2);
			queue.serve();
			cout<<setw(4)<<num1+num2;
			queue.append(num1+num2);
			num1=num2;	
		}	
		cout<<setw(4)<<1<<endl;
		queue.append(1); 
	}
	return 0;
}



