#include <iostream> 
#include<stdlib.h>
#define maxlen 100
using namespace std;
enum error_code {success,overflow,underflow};
template<typename T>
struct node
{
	T data;
	node<T>* next;
};
template<typename T>
class Stack
{
	public:
        Stack();
        ~Stack(){while(!empty()) pop();}; 
        bool empty()const;
        bool full() const;
	    T get_top() const;
		error_code push(const T x);
		error_code pop();
        int getsize()const;
    private:
        int count;
        node<T>* top;
};
template<typename T>
Stack<T>::Stack()
{
	count = 0;
	top=NULL;
}
template<typename T>
bool Stack<T>::empty()const
{
	return count == 0;
}
template<typename T>
bool Stack<T>::full()const
{
	return count == maxlen;
}
template<typename T>
T Stack<T>::get_top()const
{
	if (empty()) 
	{
		cout<<"Õ»¿Õ£¡"; 
		exit(-1);
	}
	return top->data;
}
template<typename T>
error_code Stack<T>::push(const T x)
{
	if (full()) return overflow;
	node<T>* s=new node<T>;
	s->data=x;
	s->next=top;
	top=s;
	count++;
	return success;
}
template<typename T>
error_code Stack<T>::pop()
{
	if (empty()) return underflow;
	node<T>* u=new node<T>;
	u=top;
	top=top->next;
	delete u;
	count--;
	return success;
}
template<typename T>
int Stack<T>::getsize()const
{
	return count;
}
int main()
{
	Stack<int> stack;
	for (int i = 1; i <= 8; i++)
		stack.push(i);
	stack.pop();
	stack.pop();
	stack.push(9);
	cout << stack.get_top() << endl;
	return 0;
}
