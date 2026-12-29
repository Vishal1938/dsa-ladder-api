import java.util.*;

class Solution {
    public List<String> topKWords(String[] words, int k) {
        List<String> distinct = new ArrayList<>();
        for (String w : words) if (!distinct.contains(w)) distinct.add(w);
        int[] freq = new int[distinct.size()];
        for (int i = 0; i < distinct.size(); i++)                 // count each tag by rereading the whole list
            for (String w : words) if (w.equals(distinct.get(i))) freq[i]++;
        List<String> top = new ArrayList<>();
        boolean[] taken = new boolean[distinct.size()];
        for (int r = 0; r < Math.min(k, distinct.size()); r++) {
            int best = -1;
            for (int i = 0; i < distinct.size(); i++) {
                if (taken[i]) continue;
                if (best < 0 || freq[i] > freq[best]
                        || (freq[i] == freq[best] && distinct.get(i).compareTo(distinct.get(best)) < 0)) best = i;
            }
            taken[best] = true;
            top.add(distinct.get(best));
        }
        return top;
    }
}
