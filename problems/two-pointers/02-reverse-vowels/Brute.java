import java.util.*;

class Solution {
    public String reverseVowels(String s) {
        List<Character> found = new ArrayList<>();                  // pull the vowels out, reverse, put back
        for (int i = 0; i < s.length(); i++)
            if ("aeiouAEIOU".indexOf(s.charAt(i)) >= 0) found.add(s.charAt(i));
        Collections.reverse(found);
        char[] out = s.toCharArray();
        int at = 0;
        for (int i = 0; i < out.length; i++)
            if ("aeiouAEIOU".indexOf(out[i]) >= 0) out[i] = found.get(at++);
        return new String(out);
    }
}
