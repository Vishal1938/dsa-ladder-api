import java.util.*;

class Solution {
    public long sumNumbers(TreeNode root) {
        List<String> spelled = new ArrayList<>();            // spell every branch out, then read the numbers back
        walk(root, new StringBuilder(), spelled);
        long sum = 0;
        for (String number : spelled) sum += Long.parseLong(number);
        return sum;
    }

    private void walk(TreeNode node, StringBuilder digits, List<String> spelled) {
        if (node == null) return;
        digits.append((char) ('0' + node.val));
        if (node.left == null && node.right == null) spelled.add(digits.toString());
        walk(node.left, digits, spelled);
        walk(node.right, digits, spelled);
        digits.deleteCharAt(digits.length() - 1);
    }
}
