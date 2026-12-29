import java.util.*;

class Solution {
    public List<String> topKWords(String[] words, int k) {
        Map<String, Integer> count = new HashMap<>();
        for (String w : words) count.merge(w, 1, Integer::sum);
        List<String> distinct = new ArrayList<>(count.keySet());
        distinct.sort((p, q) -> {
            int byCount = Integer.compare(count.get(q), count.get(p));
            return byCount != 0 ? byCount : p.compareTo(q);       // equally common: alphabetical order
        });
        return new ArrayList<>(distinct.subList(0, Math.min(k, distinct.size())));
    }
}
