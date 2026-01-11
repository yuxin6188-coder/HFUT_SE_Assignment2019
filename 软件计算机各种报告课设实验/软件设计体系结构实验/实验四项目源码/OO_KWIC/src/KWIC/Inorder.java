package KWIC;


import java.util.ArrayList;
import java.util.StringTokenizer;

/**
 *
 * @author huihui
 * 进行排序处理
 */
public class Inorder {
    private String text=null;
    private String a="";
    private ArrayList<String> texts;
    private Move mo=null;
    private ArrayList<String> tokens = new ArrayList<String>();
    public String getText() {
        return text;
    }

    public void setText( String text) {
        mo=new Move();
        mo.setText(text);
        texts=mo.getText();
//		System.out.println(texts.get(0));
        for(String ss:texts) {
            StringTokenizer tokener = new StringTokenizer(ss, "\n");
            String token = new String();
            int index;
            int count = tokener.countTokens();
            for (int j = 0; j < count; j++) {// 将一行解析，并且将解析的word加入ArrayList中
                token = tokener.nextToken();
                tokens.add(token);
            }
        }
        tokens.sort(null);
        for(String ss:tokens) {
            a=a+ss+"\n";
        }
        this.text = a;
    }

}

