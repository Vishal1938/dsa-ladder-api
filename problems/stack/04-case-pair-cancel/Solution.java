import java.util.*;

class Solution {
    public String cancelCasePairs(String s) {
        char[] kept = new char[s.length()];
        int size = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (size > 0 && kept[size - 1] != c && Character.toLowerCase(kept[size - 1]) == Character.toLowerCase(c)) size--;
            else kept[size++] = c;
        }
        return new String(kept, 0, size);
    }
}
