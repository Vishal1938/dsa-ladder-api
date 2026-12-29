import java.util.*;

class Solution {
    public String reverseVowels(String s) {
        char[] out = s.toCharArray();
        int left = 0, right = out.length - 1;
        while (left < right) {
            while (left < right && !isVowel(out[left])) left++;     // walk past what must not move
            while (left < right && !isVowel(out[right])) right--;
            if (left < right) {
                char t = out[left];
                out[left++] = out[right];
                out[right--] = t;
            }
        }
        return new String(out);
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
