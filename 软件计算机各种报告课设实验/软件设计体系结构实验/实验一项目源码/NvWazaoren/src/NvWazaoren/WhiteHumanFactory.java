package NvWazaoren;

public class WhiteHumanFactory extends AbstractHumanFactory{
    public Man createMan(){
        return new WhiteMan();
    }
    public Woman createWoman(){
        return new WhiteWoman();
    }
}
