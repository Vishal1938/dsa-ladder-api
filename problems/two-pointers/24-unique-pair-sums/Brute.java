import java.util.*;

class Solution {
    public List<List<Integer>> uniquePairs(int[] nums, int target) {
        Set<List<Integer>> seen = new TreeSet<>((p, q) -> {
            int byFirst = Integer.compare(p.get(0), q.get(0));
            return byFirst != 0 ? byFirst : Integer.compare(p.get(1), q.get(1));
        });
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if ((long) nums[i] + nums[j] == target)
                    seen.add(List.of(Math.min(nums[i], nums[j]), Math.max(nums[i], nums[j])));
        return new ArrayList<>(seen);
    }
}
