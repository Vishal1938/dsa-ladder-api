import java.util.*;

class Solution {
    public String decode(String s) {
        StringBuilder rest = new StringBuilder(s);
        while (true) {                              // expand an innermost group, then look again
            int open = -1;
            for (int i = 0; i < rest.length(); i++) {
                if (rest.charAt(i) == '[') open = i;
                else if (rest.charAt(i) == ']' && open >= 0) {
                    int from = open;
                    while (from > 0 && Character.isDigit(rest.charAt(from - 1))) from--;
                    int times = Integer.parseInt(rest.substring(from, open));
                    String inside = rest.substring(open + 1, i);
                    StringBuilder grown = new StringBuilder();
                    for (int k = 0; k < times; k++) grown.append(inside);
                    rest.replace(from, i + 1, grown.toString());
                    open = -2;
                    break;
                }
            }
            if (open != -2) break;
        }
        return rest.toString();
    }
}
