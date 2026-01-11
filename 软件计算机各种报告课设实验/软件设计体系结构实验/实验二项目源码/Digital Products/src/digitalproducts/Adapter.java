package digitalproducts;

public class Adapter implements DigitalProducts{
    private SmallBulb smallBulb = new SmallBulb();

    public void charge() {
        smallBulb.electrify();
    }
}
