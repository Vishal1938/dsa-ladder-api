import java.util.*;

class Solution {
    public String removeKDigits(String num, int k) {
        char[] kept = new char[num.length()];
        int size = 0, left = k;
        for (int i = 0; i < num.length(); i++) {
            char c = num.charAt(i);
            while (left > 0 && size > 0 && kept[size - 1] > c) { size--; left--; }
            kept[size++] = c;
        }
        size -= left;                               // still have rubbings: take them off the end
        int from = 0;
        while (from < size - 1 && kept[from] == '0') from++;
        return size <= 0 ? "0" : new String(kept, from, size - from);
    }
}
