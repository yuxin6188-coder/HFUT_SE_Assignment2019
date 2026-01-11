package TomCry;

public class Client
{

    public static void main(String[] args)
    {
        MySubject subject=new Cat();

        MyObserver obs1,obs2;
        obs1=new Mouse();
        obs2=new Dog();

        subject.attach(obs1);
        subject.attach(obs2);

        subject.cry();
    }
}
