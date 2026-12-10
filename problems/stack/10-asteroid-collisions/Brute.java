import java.util.*;

class Solution {
    public int[] collide(int[] asteroids) {
        List<Integer> rest = new ArrayList<>();
        for (int a : asteroids) rest.add(a);
        boolean changed = true;
        while (changed) {                           // resolve the leftmost collision, then start again
            changed = false;
            for (int i = 0; i + 1 < rest.size(); i++) {
                int left = rest.get(i), right = rest.get(i + 1);
                if (left > 0 && right < 0) {
                    if (left < -right) rest.remove(i);
                    else if (left > -right) rest.remove(i + 1);
                    else rest.subList(i, i + 2).clear();
                    changed = true;
                    break;
                }
            }
        }
        int[] out = new int[rest.size()];
        for (int i = 0; i < out.length; i++) out[i] = rest.get(i);
        return out;
    }
}
