import java.util.*;

class Solution {
    public String applyStars(String s) {
        StringBuilder rest = new StringBuilder(s);
        while (true) {                              // apply the leftmost star, then start again
            int at = rest.indexOf("*");
            if (at < 0) break;
            if (at == 0) rest.delete(0, 1);
            else rest.delete(at - 1, at + 1);
        }
        return rest.toString();
    }
}
