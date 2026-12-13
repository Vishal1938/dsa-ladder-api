import java.util.*;

class Solution {
    public boolean isSymmetric(TreeNode root) {
        if (root == null) return true;
        StringBuilder forwards = new StringBuilder(), backwards = new StringBuilder();
        write(root.left, forwards, false);                   // spell both halves out and compare the text
        write(root.right, backwards, true);
        return forwards.toString().equals(backwards.toString());
    }

    /** The subtree written out with explicit gaps; mirrored means "right child first". */
    private void write(TreeNode node, StringBuilder sb, boolean mirrored) {
        if (node == null) {
            sb.append("_,");
            return;
        }
        sb.append(node.val).append(',');
        write(mirrored ? node.right : node.left, sb, mirrored);
        write(mirrored ? node.left : node.right, sb, mirrored);
    }
}
