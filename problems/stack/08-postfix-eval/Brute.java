import java.util.*;

class Solution {
    public long evalPostfix(String[] tokens) {
        List<String> rest = new ArrayList<>(Arrays.asList(tokens));
        while (rest.size() > 1) {                   // reduce the leftmost "number number operator" triple
            for (int i = 2; i < rest.size(); i++) {
                if (!isOperator(rest.get(i)) || isOperator(rest.get(i - 1)) || isOperator(rest.get(i - 2))) continue;
                long left = Long.parseLong(rest.get(i - 2)), right = Long.parseLong(rest.get(i - 1));
                long value = switch (rest.get(i).charAt(0)) {
                    case '+' -> left + right;
                    case '-' -> left - right;
                    case '*' -> left * right;
                    default -> left / right;
                };
                rest.subList(i - 2, i + 1).clear();
                rest.add(i - 2, String.valueOf(value));
                break;
            }
        }
        return Long.parseLong(rest.get(0));
    }

    private boolean isOperator(String t) {
        return t.length() == 1 && !Character.isDigit(t.charAt(0));
    }
}
