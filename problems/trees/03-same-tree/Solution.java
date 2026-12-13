import java.util.*;

class Solution {
    public boolean sameTree(TreeNode a, TreeNode b) {
        if (a == null || b == null) return a == b;   // both gone is a match, one gone is not
        if (a.val != b.val) return false;
        return sameTree(a.left, b.left) && sameTree(a.right, b.right);
    }
}
