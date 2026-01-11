package teaching;

import java.util.*;
import static teaching.ArgsException.ErrorCode.*;

public class StringArgumentMarshaler implements ArgumentMarshaler {
	private String stringValue = "";

	public void set(Iterator<String> currentArgument) throws ArgsException {
		try{
			stringValue = currentArgument.next();
		} catch (NoSuchElementException e) {
			throw new ArgsException(MISSING_STRING);
		}		
	}

	@Override
	public Object get() {
		return null;
	}

	public static String getValue(ArgumentMarshaler am)
	{
		if (am != null && am instanceof StringArgumentMarshaler) 
			return ((StringArgumentMarshaler) am). stringValue;
		else
			return "";
	}

}
