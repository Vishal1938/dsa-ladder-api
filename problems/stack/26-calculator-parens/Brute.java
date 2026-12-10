import java.util.*;

class Solution {
    private String text;
    private int at;

    public long calculateWithParens(String expr) {
        StringBuilder tight = new StringBuilder();  // drop the spaces, then parse by recursive descent
        for (int i = 0; i < expr.length(); i++) if (expr.charAt(i) != ' ') tight.append(expr.charAt(i));
        text = tight.toString();
        at = 0;
        return sum();
    }

    /** A run of terms joined by + and -. */
    private long sum() {
        long value = term();
        while (at < text.length() && (text.charAt(at) == '+' || text.charAt(at) == '-')) {
            boolean plus = text.charAt(at++) == '+';
            long next = term();
            value = plus ? value + next : value - next;
        }
        return value;
    }

    /** A number, a bracket, or either of those negated. */
    private long term() {
        if (text.charAt(at) == '-') { at++; return -term(); }
        if (text.charAt(at) == '(') {
            at++;
            long inside = sum();
            at++;                                   // the matching ')'
            return inside;
        }
        long value = 0;
        while (at < text.length() && Character.isDigit(text.charAt(at))) value = value * 10 + (text.charAt(at++) - '0');
        return value;
    }
}
