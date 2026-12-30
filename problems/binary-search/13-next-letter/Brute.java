import java.util.*;

class Solution {
    public char nextLetter(char[] letters, char target) {
        for (char c : letters) if (c > target) return c;
        return letters[0];
    }
}
