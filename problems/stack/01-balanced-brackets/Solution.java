import java.util.*;

class Solution {
    public boolean isBalanced(String s) {
        char[] stack = new char[s.length()];
        int depth = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(' || c == '[' || c == '{') stack[depth++] = c;
            else {
                if (depth == 0) return false;
                char open = stack[--depth];
                if (c == ')' && open != '(') return false;
                if (c == ']' && open != '[') return false;
                if (c == '}' && open != '{') return false;
            }
        }
        return depth == 0;
    }
}
