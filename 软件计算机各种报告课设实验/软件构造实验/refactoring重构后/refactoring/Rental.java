package refactoring;

public class Rental {
	int getFrequentRenterPoints() {
		return _movie.getFrequentRenterPoints(_daysRented);
	}
		double getcharge() {
		return _movie.getcharge(_daysRented);
	}
	private Movie _movie;
	private int _daysRented;
	
	public Rental(Movie movie, int daysRented)
	{
		_movie = movie;
		_daysRented = daysRented;
	}
	
	public int getDaysRented()
	{
		return _daysRented;
	}
	
	public Movie getMovie()
	{
		return _movie;
	}

}
