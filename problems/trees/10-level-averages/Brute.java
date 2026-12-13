import java.util.*;

class Solution {
    public double[] levelAverages(TreeNode root) {
        List<List<Integer>> levels = levels(root);
        double[] answer = new double[levels.size()];
        for (int i = 0; i < answer.length; i++) {
            long sum = 0;
            for (int value : levels.get(i)) sum += value;
            answer[i] = (double) sum / levels.get(i).size();
        }
        return answer;
    }

    /** The values of each level, left to right, collected depth first instead of with a queue. */
    private List<List<Integer>> levels(TreeNode root) {
        List<List<Integer>> out = new ArrayList<>();
        collect(root, 0, out);
        return out;
    }

    private void collect(TreeNode node, int depth, List<List<Integer>> out) {
        if (node == null) return;
        if (depth == out.size()) out.add(new ArrayList<>());
        out.get(depth).add(node.val);
        collect(node.left, depth + 1, out);          // the whole left subtree lands before the right one starts
        collect(node.right, depth + 1, out);
    }
}
