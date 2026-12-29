import java.util.*;

class Solution {
    public String squashSpaces(String s) {
        char[] out = new char[s.length()];
        int write = 0;
        for (int read = 0; read < s.length(); read++) {
            char c = s.charAt(read);
            if (c != ' ') out[write++] = c;
            // a space only earns its place after a letter, which rules out the leading run too
            else if (write > 0 && out[write - 1] != ' ') out[write++] = ' ';
        }
        while (write > 0 && out[write - 1] == ' ') write--;      // and that leaves at most one at the end
        return new String(out, 0, write);
    }
}
