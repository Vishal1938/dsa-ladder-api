import java.util.*;

class Solution {
    public String removeKDigits(String num, int k) {
        StringBuilder rest = new StringBuilder(num);
        for (int done = 0; done < k; done++) {      // each round, rub out the first digit bigger than its right neighbour
            int at = rest.length() - 1;
            for (int i = 0; i + 1 < rest.length(); i++)
                if (rest.charAt(i) > rest.charAt(i + 1)) { at = i; break; }
            rest.delete(at, at + 1);
        }
        int from = 0;
        while (from < rest.length() - 1 && rest.charAt(from) == '0') from++;
        return rest.length() == 0 ? "0" : rest.substring(from);
    }
}
