package KWIC;

import java.util.ArrayList;
import java.util.StringTokenizer;

/**
 *
 * @author huihui
 * 进行移位操作
 */
public class Move {
    private Text tet = null;
    private static ArrayList<String> text=new ArrayList<String>();
    private  ArrayList<String> texts=new ArrayList<String>();
    private String s="";
    public void setText(String text) {
        tet = new Text();
        tet.setText(text);
        text = tet.getText();
        StringTokenizer tokener = new StringTokenizer(text, "\n");
        String token = new String();
        int index;
        ArrayList<String> tokens = new ArrayList<String>();
        int count = tokener.countTokens();
        for (int j = 0; j < count; j++) {// 将一行解析，并且将解析的word加入ArrayList中
            token = tokener.nextToken();
            tokens.add(token);

        }
//		System.out.println("切分形成句子\n"+tokens.get(1));//没有问题
        for(int i=0;i<tokens.size();i++) {
            this.text.add(mmove(tokens.get(i)));
        }
        System.out.println(this.text.size());
    }
    private static String mmove(String s) {
        StringTokenizer tokener = new StringTokenizer(s, " ");
        // 2、进行移位操作
        String token = new String();
        int index;
        ArrayList<String> tokens = new ArrayList<String>();
        int count = tokener.countTokens();
        for (int j = 0; j < count; j++) {// 将一行解析，并且将解析的word加入ArrayList中
            token = tokener.nextToken();
            tokens.add(token);
        }
        ArrayList<String> kwicList = new ArrayList<String>();
        // 对ArrayList中的字进行循环移位，得出最后结果
        for (int i = 0; i < count; i++) {
            index = i;
            StringBuffer linebuffer = new StringBuffer();
            for (int j = 0; j < count; j++) {
                if (index >= count)
                    index = 0;
                linebuffer.append(tokens.get(index));
                linebuffer.append(" ");
                index++;
            }
            String line = linebuffer.toString();
            kwicList.add(line);
        }
        for(int i=1;i<kwicList.size();i++) {
            s=s+"\n"+kwicList.get(i);
        }
//		System.out.println("movezhong \n"+s);
        return s;
    }
    public static ArrayList<String> getText() {
        return text;
    }
}