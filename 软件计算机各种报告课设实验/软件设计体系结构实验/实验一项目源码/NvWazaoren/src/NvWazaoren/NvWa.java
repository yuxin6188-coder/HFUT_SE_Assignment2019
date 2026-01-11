package NvWazaoren;

public class NvWa {
    public static void main(String[] args) {
        AbstractHumanFactory factory = null;

        factory = new BlackHumanFactory() ;
        Man blackMan = factory.createMan();
        blackMan.pringGender();
        blackMan.printColor();
        Woman blackWoman = factory.createWoman();
        blackWoman.pringGender();
        blackWoman.printColor();

        factory = new WhiteHumanFactory() ;
        Man whiteMan = factory.createMan();
        whiteMan.pringGender();
        whiteMan.printColor();
        Woman whiteWoman = factory.createWoman();
        whiteWoman.pringGender();
        whiteWoman.printColor();

        factory = new YellowHumanFactory() ;
        Man yellowMan = factory.createMan();
        yellowMan.pringGender();
        yellowMan.printColor();
        Woman yellowWoman = factory.createWoman();
        yellowWoman.pringGender();
        yellowWoman.printColor();


    }
}
