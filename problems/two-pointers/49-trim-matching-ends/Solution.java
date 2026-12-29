import java.util.*;

class Solution {
    public int minLengthAfterTrims(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right && s.charAt(left) == s.charAt(right)) {
            char c = s.charAt(left);
            while (left <= right && s.charAt(left) == c) left++;      // the whole run off the front
            while (right >= left && s.charAt(right) == c) right--;    // and the whole run off the back
        }
        return right - left + 1;
    }
}
