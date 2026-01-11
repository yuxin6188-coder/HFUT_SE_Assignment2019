package NvWazaoren;

public class YellowHumanFactory extends AbstractHumanFactory{
    public Man createMan(){
        return new YellowMan();
    }
    public Woman createWoman(){
        return new YellowWoman();
    }
}
