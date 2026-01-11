class Queue
{
	protected:
	int count,maxlen,front,rear;
	
	public:
	Queue();
	Queue(int x);
	bool empty();
	bool full();
	int get_front(int *p);
	void push(int *p,int x);  
	void pop();

};


