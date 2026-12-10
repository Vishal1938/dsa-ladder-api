import java.util.*;

class Solution {
    public long calculate(String expr) {
        List<String> tokens = new ArrayList<>();
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (c == ' ') continue;
            if (!Character.isDigit(c)) { tokens.add(String.valueOf(c)); continue; }
            int from = i;
            while (i < expr.length() && Character.isDigit(expr.charAt(i))) i++;
            tokens.add(expr.substring(from, i));
            i--;
        }
        for (int pass = 0; pass < 2; pass++) {      // first every * and /, then every + and -
            String wanted = pass == 0 ? "*/" : "+-";
            int at = 1;
            while (at < tokens.size()) {
                String op = tokens.get(at);
                if (op.length() == 1 && wanted.indexOf(op.charAt(0)) >= 0) {
                    long left = Long.parseLong(tokens.get(at - 1)), right = Long.parseLong(tokens.get(at + 1));
                    long value = switch (op.charAt(0)) {
                        case '*' -> left * right;
                        case '/' -> left / right;
                        case '+' -> left + right;
                        default -> left - right;
                    };
                    tokens.subList(at - 1, at + 2).clear();
                    tokens.add(at - 1, String.valueOf(value));
                } else at += 2;
            }
        }
        return Long.parseLong(tokens.get(0));
    }
}
