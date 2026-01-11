package refactoring;

public class Movie {
	int getFrequentRenterPoints(int daysRented) {
		return _price.getFrequentRenterPoints(daysRented);
	}

	double getcharge(int daysRented) {
		return _price.getcharge(daysRented);
	}
	public static final int CHILDRENS = 2;
	public static final int REGULAR = 0;
	public static final int NEW_RELEASE = 1;

	public Movie(String title, int priceCode)
	{
		_title = title;
		setPriceCode(priceCode);
	}

	public int getPriceCode()
	{
		return _price.getPriceCode();
	}
	public void setPriceCode(int arg)
	{
		switch (arg){
			case REGULAR:
				_price = new RegularPrice();
				break;
			case CHILDRENS:
				_price = new ChildrensPrice();
				break;
			case NEW_RELEASE:
				_price = new NewReleasePrice();
				break;
			default:
				throw new IllegalArgumentException("Incorrect Price Code");
		}
	}
	private Price _price;

	private String _title;
	public String getTitle()
	{
		return _title;
	}
}

abstract class Price {
	int getFrequentRenterPoints(int daysRented) {
			return 1;
	}
	abstract double getcharge(int daysRented);
	abstract int getPriceCode() ;
}
class ChildrensPrice extends Price {
	double getcharge(int daysRented) {
		double result = 1.5;
		if (daysRented > 3)
			result += (daysRented - 3) * 1.5;
		return result;
	}
	int getPriceCode() {
		return Movie.CHILDRENS;
	}
}
class NewReleasePrice extends Price {
	int getFrequentRenterPoints(int daysRented) {
			return (daysRented > 1) ? 2 : 1 ;
	}
	double getcharge(int daysRented) { return daysRented*3; }
	int getPriceCode() {
		return Movie.NEW_RELEASE;
	}

}
class RegularPrice extends Price {
	double getcharge(int daysRented) {
		double result = 2;
		if (daysRented > 2)
			result += (daysRented - 2) * 1.5;
		return result;
	}
	int getPriceCode() {
		return Movie.REGULAR;
	}
}