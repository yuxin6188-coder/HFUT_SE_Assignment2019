class Stack
{
	protected:
	int count,maxlen;
	
	public:
	Stack();
	Stack(int x);
	bool empty();
	bool full();
	int get_top(int *p);
	void push(int *p,int x);  
	void pop();

};


