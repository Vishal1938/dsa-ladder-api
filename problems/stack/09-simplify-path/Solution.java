import java.util.*;

class Solution {
    public String simplifyPath(String path) {
        String[] pieces = path.split("/");
        String[] stack = new String[pieces.length];
        int depth = 0;
        for (String piece : pieces) {
            if (piece.isEmpty() || piece.equals(".")) continue;
            if (piece.equals("..")) {
                if (depth > 0) depth--;
            } else stack[depth++] = piece;
        }
        if (depth == 0) return "/";
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < depth; i++) out.append('/').append(stack[i]);
        return out.toString();
    }
}
