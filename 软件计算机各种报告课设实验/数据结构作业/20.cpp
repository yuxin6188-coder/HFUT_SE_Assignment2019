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
    T get_front()const;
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
    front->next=NULL;
	rear=front;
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
T Queue<T>::get_front()const
{
    if (empty())      
   {
		cout<<"当前队列为空！";
		exit(-1); 
   }
    return front->next->data;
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
error_code Queue<T>::serve()
{
    if (empty())   
        return underflow;
	node<T>* u=front->next;   
    front->next=u->next;
    delete u;
    count--;
    if(front->next==NULL) 
    	rear=front;
    return  succese;
}
int main()
{
	Queue<int> queue;
	for(int i=1;i<=5;i++)
		queue.append(i);
	queue.serve();
	queue.serve();
	queue.serve();
	queue.append(6);
	queue.append(7);
	for(int i=0;i<10;i++)
		queue.serve();
	cout<<queue.get_front();
	return 0;
}

