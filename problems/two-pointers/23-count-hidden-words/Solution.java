import java.util.*;

class Solution {
    public int countHiddenWords(String s, String[] words) {
        List<List<int[]>> waiting = new ArrayList<>();           // one queue per letter being waited for
        for (int c = 0; c < 26; c++) waiting.add(new ArrayList<>());
        for (int w = 0; w < words.length; w++)
            waiting.get(words[w].charAt(0) - 'a').add(new int[]{w, 0});
        int hidden = 0;
        for (int i = 0; i < s.length(); i++) {
            List<int[]> ready = waiting.get(s.charAt(i) - 'a');
            if (ready.isEmpty()) continue;
            List<int[]> moving = new ArrayList<>(ready);         // this queue empties and refills below
            ready.clear();
            for (int[] at : moving) {
                int w = at[0], next = at[1] + 1;
                if (next == words[w].length()) hidden++;         // that word has run out of letters to need
                else waiting.get(words[w].charAt(next) - 'a').add(new int[]{w, next});
            }
        }
        return hidden;
    }
}
