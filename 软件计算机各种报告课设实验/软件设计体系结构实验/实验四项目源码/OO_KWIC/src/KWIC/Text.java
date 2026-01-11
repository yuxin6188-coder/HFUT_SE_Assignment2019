package KWIC;

import java.io.BufferedReader;
import java.io.FileNotFoundException;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;

/**
 *
 * @author huihui
 *  这是一个文本类，专门负责构建文本对象，读取数据并构建数据的对象
 */
public class Text {
    private String text;
    private BufferedReader bufread=null;
    private ArrayList<String> list=new ArrayList<String>();
    private String s=" ";
    public String getText() {
        return text;
    }
    public void setText(String text) {
        try {
            bufread= new BufferedReader(new FileReader(text));
        } catch (FileNotFoundException e) {
            // TODO Auto-generated catch block
            e.printStackTrace();
        }
        try {
            while((s=bufread.readLine())!=null) {
                this.text=s+"\n"+bufread.readLine();
            }
//			System.out.println("读入文件\n"+this.text+"\n读入文件没有问题\n");
        } catch (IOException e) {
            // TODO Auto-generated catch block
            e.printStackTrace();
        }
    }
}
