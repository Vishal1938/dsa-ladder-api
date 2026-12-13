import java.util.*;

class Solution {
    public long countPathSums(TreeNode root, long target) {
        Map<Long, Long> above = new HashMap<>();             // how many prefixes of the current route have each total
        above.put(0L, 1L);
        return count(root, 0, target, above);
    }

    private long count(TreeNode node, long sum, long target, Map<Long, Long> above) {
        if (node == null) return 0;
        sum += node.val;
        long found = above.getOrDefault(sum - target, 0L);   // every earlier prefix that leaves exactly target
        above.merge(sum, 1L, Long::sum);
        found += count(node.left, sum, target, above) + count(node.right, sum, target, above);
        above.merge(sum, -1L, Long::sum);                    // this node is no longer on the route
        return found;
    }
}
