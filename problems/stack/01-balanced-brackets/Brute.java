import java.util.*;

class Solution {
    public boolean isBalanced(String s) {
        String rest = s;
        while (true) {                              // rub out any pair that is already side by side
            String shorter = rest.replace("()", "").replace("[]", "").replace("{}", "");
            if (shorter.equals(rest)) break;
            rest = shorter;
        }
        return rest.isEmpty();
    }
}
