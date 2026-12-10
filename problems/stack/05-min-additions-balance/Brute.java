import java.util.*;

class Solution {
    public int minAdditions(String s) {
        String rest = s;
        while (true) {                              // whatever survives all cancelling needs a partner each
            String shorter = rest.replace("()", "");
            if (shorter.equals(rest)) break;
            rest = shorter;
        }
        return rest.length();
    }
}
