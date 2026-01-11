class stack
{
	public:
	stack();
	stack(int x);
	bool empty()const;
	bool full()const;
	int get_top(int *p)const;
    void push(int *p,int x);
    void pop();
    private:
    int count,maxlen;
};
