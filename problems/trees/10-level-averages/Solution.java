import java.util.*;

class Solution {
    public double[] levelAverages(TreeNode root) {
        List<Double> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();
            long sum = 0;                                    // a level of big readings overflows an int
            for (int left = waiting; left > 0; left--) {
                TreeNode node = queue.poll();
                sum += node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            out.add((double) sum / waiting);
        }
        double[] answer = new double[out.size()];
        for (int i = 0; i < answer.length; i++) answer[i] = out.get(i);
        return answer;
    }
}
