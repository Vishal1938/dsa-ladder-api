import java.util.*;

class Solution {
    public String decode(String s) {
        Deque<StringBuilder> saved = new ArrayDeque<>();
        Deque<Integer> counts = new ArrayDeque<>();
        StringBuilder cur = new StringBuilder();
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) count = count * 10 + (c - '0');
            else if (c == '[') {
                saved.push(cur);
                counts.push(count);
                cur = new StringBuilder();
                count = 0;
            } else if (c == ']') {
                StringBuilder outer = saved.pop();
                int times = counts.pop();
                for (int k = 0; k < times; k++) outer.append(cur);
                cur = outer;
            } else cur.append(c);
        }
        return cur.toString();
    }
}
