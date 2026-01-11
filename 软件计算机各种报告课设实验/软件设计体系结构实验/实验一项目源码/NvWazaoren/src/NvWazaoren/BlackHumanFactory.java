package NvWazaoren;

public class BlackHumanFactory extends AbstractHumanFactory{
    public Man createMan(){
        return new BlackMan();
    }
    public Woman createWoman(){
        return new BlackWoman();
    }
}
