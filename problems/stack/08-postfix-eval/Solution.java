import java.util.*;

class Solution {
    public long evalPostfix(String[] tokens) {
        long[] stack = new long[tokens.length];
        int size = 0;
        for (String t : tokens) {
            if (t.length() > 1 || Character.isDigit(t.charAt(0))) {
                stack[size++] = Long.parseLong(t);
                continue;
            }
            long right = stack[--size], left = stack[--size];
            stack[size++] = switch (t.charAt(0)) {
                case '+' -> left + right;
                case '-' -> left - right;
                case '*' -> left * right;
                default -> left / right;
            };
        }
        return stack[0];
    }
}
