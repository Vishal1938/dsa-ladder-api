import java.util.*;

class Solution {
    public String simplifyPath(String path) {
        List<String> pieces = new ArrayList<>(Arrays.asList(path.split("/")));
        boolean changed = true;
        while (changed) {                           // remove the leftmost piece that can be resolved
            changed = false;
            for (int i = 0; i < pieces.size(); i++) {
                String piece = pieces.get(i);
                if (piece.isEmpty() || piece.equals(".")) {
                    pieces.remove(i);
                    changed = true;
                    break;
                }
                if (piece.equals("..")) {
                    if (i > 0) pieces.remove(i - 1);
                    pieces.remove(i > 0 ? i - 1 : i);
                    changed = true;
                    break;
                }
            }
        }
        if (pieces.isEmpty()) return "/";
        return "/" + String.join("/", pieces);
    }
}
