import java.util.*;

class Solution {
    public char nextLetter(char[] letters, char target) {
        int lo = 0, hi = letters.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid;
        }
        return lo == letters.length ? letters[0] : letters[lo];
    }
}
