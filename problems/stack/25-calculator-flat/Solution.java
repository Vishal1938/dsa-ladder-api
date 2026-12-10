import java.util.*;

class Solution {
    public long calculate(String expr) {
        long total = 0, term = 0;
        char pending = '+';
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (Character.isDigit(c)) {
                long value = 0;
                while (i < expr.length() && Character.isDigit(expr.charAt(i))) value = value * 10 + (expr.charAt(i++) - '0');
                i--;
                switch (pending) {
                    case '+' -> { total += term; term = value; }
                    case '-' -> { total += term; term = -value; }
                    case '*' -> term *= value;
                    default -> term /= value;
                }
            } else if (c != ' ') pending = c;
        }
        return total + term;
    }
}
