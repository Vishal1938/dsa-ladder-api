import java.util.*;

class Solution {
    public String squashSpaces(String s) {
        StringBuilder sb = new StringBuilder();                  // split the text up and put it back together
        for (String part : s.split(" ")) {
            if (part.isEmpty()) continue;
            if (sb.length() > 0) sb.append(' ');
            sb.append(part);
        }
        return sb.toString();
    }
}
