import java.util.*;

class Solution {
    public long calculateWithParens(String expr) {
        long[] savedTotal = new long[expr.length() + 1];
        int[] savedSign = new int[expr.length() + 1];
        int depth = 0;
        long total = 0;
        int sign = 1;
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (Character.isDigit(c)) {
                long value = 0;
                while (i < expr.length() && Character.isDigit(expr.charAt(i))) value = value * 10 + (expr.charAt(i++) - '0');
                i--;
                total += sign * value;
                sign = 1;
            } else if (c == '+') sign = 1;
            else if (c == '-') sign = -1;
            else if (c == '(') {
                savedTotal[depth] = total;
                savedSign[depth++] = sign;
                total = 0;
                sign = 1;
            } else if (c == ')') {
                depth--;
                total = savedTotal[depth] + savedSign[depth] * total;
            }
        }
        return total;
    }
}
