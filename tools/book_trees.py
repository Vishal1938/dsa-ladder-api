"""Authoring source for the Trees problem book.
Run:  python3 tools/book_trees.py   -> writes problems/trees/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs.
Five rungs have a brute that `JudgeCli judge <slug> submit` must reject (balanced, path-sum-count, build-pre-in,
nodes-at-distance, infection-time); everywhere else the natural brute is already O(n) and is allowed to pass.

Trees travel as COMPACT level-order arrays: the root, then two slots per node in breadth-first order, children of a
null never listed, trailing nulls trimmed. That is what the harness's toTreeNode reads and its serialiser writes, and
it is why a skewed tree of 10^5 nodes is ~2 * 10^5 entries instead of the 2^100000 a heap-indexed array would need.
A returned empty tree serialises to `null`, which ProblemStore cannot accept as a written-out expected value, so the
rungs whose answer can be the empty tree leave that case to a hidden test and let the reference supply the answer.
User code runs on a 512 MB thread stack, so a recursive reference is fine even 10^5 levels deep.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "trees")
P = []

def prob(**k):
    P.append(k)

def fn(name, returns, *params):
    return {"name": name, "returns": returns, "params": [{"name": n, "type": t} for t, n in params]}

def arr(n, lo, hi, **opt):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi, **opt}

def arrr(nmin, nmax, lo, hi, **opt):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, **opt}

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def tree(n, lo, hi, shape="random", **opt):
    return {"kind": "binaryTree", "n": n, "min": lo, "max": hi, "shape": shape, **opt}

def treer(nmin, nmax, lo, hi, shape="random", **opt):
    return {"kind": "binaryTree", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, "shape": shape, **opt}

def bst(n, lo, hi, shape="random", **opt):
    return {"kind": "bst", "n": n, "min": lo, "max": hi, "shape": shape, **opt}

def bstr(nmin, nmax, lo, hi, shape="random", **opt):
    return {"kind": "bst", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, "shape": shape, **opt}

def tval(of=0, exists=1, **opt):
    return {"kind": "treeValue", "of": of, "exists": exists, **opt}

def trav(order, n, lo, hi, seed, shape="random"):
    return {"kind": "treeTraversal", "order": order, "n": n, "min": lo, "max": hi, "treeSeed": seed, "shape": shape}

def cross_trees(seed, lo=1, hi=9, **opt):
    """The standard crosscheck set for a one-tree rung: every shape at n <= 15, where edge handling goes wrong."""
    return [{"seed": seed, "count": 90, "args": [treer(0, 15, lo, hi, "random", **opt)]},
            {"seed": seed + 1, "count": 60, "args": [treer(0, 12, lo, hi, "skewed", **opt)]},
            {"seed": seed + 2, "count": 50, "args": [treer(0, 15, lo, hi, "complete", **opt)]},
            {"seed": seed + 3, "count": 40, "args": [treer(1, 7, lo, hi, "random", **opt)]}]

# ---------------------------------------------------------------- shared Java fragments

ALL_NODES = """
    /** Every node of the tree, in breadth-first order. */
    private List<TreeNode> allNodes(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            out.add(node);
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return out;
    }"""

LEVELS_DFS = """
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
    }"""

PARENTS = """
    /** Each node's parent, from one walk over the tree. */
    private Map<TreeNode, TreeNode> parents(TreeNode root) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        for (TreeNode node : allNodes(root)) {
            if (node.left != null) parent.put(node.left, node);
            if (node.right != null) parent.put(node.right, node);
        }
        return parent;
    }""" + ALL_NODES

SLOW_PARENTS = """
    /** Each node's parent, searched for from the root once per node: fine on paper, quadratic on a long chain. */
    private Map<TreeNode, TreeNode> parents(TreeNode root) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        for (TreeNode node : allNodes(root)) parent.put(node, findParent(root, node));
        return parent;
    }

    private TreeNode findParent(TreeNode root, TreeNode child) {
        for (TreeNode node : allNodes(root)) if (node.left == child || node.right == child) return node;
        return null;
    }""" + ALL_NODES

POSTORDER = """
    /** Every node with all of its descendants before it, using an explicit stack. */
    private List<TreeNode> deepestFirst(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        ArrayDeque<TreeNode> stack = new ArrayDeque<>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node);
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        Collections.reverse(out);                    // a reversed preorder has every child before its parent
        return out;
    }"""

# ============================== Stage 1: recursion basics ==============================
prob(slug="tree-height", stage=0, title="How Deep Is the Tree", difficulty="Easy",
 whats="depth(node) = 1 + max(depth(left), depth(right)): work out the children's answers first and trust them.",
 f=fn("maxDepth", "int", ("TreeNode", "root")),
 statement="""
A company's reporting lines are stored as a tree: every person holds a link to at most two people who report to them. HR wants to know how many management layers the company has.

Return the number of nodes on the longest path from the root down to a leaf. An empty tree has 0 layers.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Suppose someone has already told you how deep the left subtree and the right subtree are. What is the answer for the whole tree?",
        "What is the depth of a tree with no nodes at all?",
        "Does it matter what the values are?"],
 trigger="“How deep / how big is this tree?” → ask both children and combine their answers.",
 examples=[([[6, 2, 9, None, 4, 7]], 3, "The longest route is 6 → 2 → 4, three nodes deep (6 → 9 → 7 is just as long)."),
           ([[5]], 1, "A lone root is one layer."),
           ([[8, 3]], 2, "")],
 tests=[[[]], [[1]], [[1, 2, None, 3]], [[1, None, 2, None, 3]], [[4, 2, 6, 1, 3, 5, 7]], [[9, None, 8]]],
 gen=[{"seed": 1101, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed")]},
      {"seed": 1102, "count": 1, "args": [tree(100000, 1, 9, "skewed", skewed="left")]},
      {"seed": 1103, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 1104, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(101),
 ref="""
    public int maxDepth(TreeNode root) {
        if (root == null) return 0;
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }""",
 brute="""
    public int maxDepth(TreeNode root) {
        int layers = 0;                              // count the levels with a queue instead of recursing
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            layers++;
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return layers;
    }""")

prob(slug="mirror-tree", stage=0, title="Mirror the Tree", difficulty="Easy",
 whats="Swap a node's two children, then do the same to both of them.",
 f=fn("invert", "TreeNode", ("TreeNode", "root")),
 statement="""
A knockout draw is drawn as a tree, and the organisers want to print the mirror image of it, so that what was on the left of every fixture appears on the right.

Swap the two children of every node and return the root of the mirrored tree.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["What has to happen at the root for the printed picture to come out mirrored?",
        "Once the root's two children have traded places, what is still wrong further down?",
        "Does the order of 'swap here' and 'mirror the children' matter?"],
 examples=[([[7, 3, 11, 1, 5]], [7, 11, 3, None, None, 5, 1], "The 3 and the 11 trade places, and so do the 1 and the 5 underneath."),
           ([[2, 1, 3]], [2, 3, 1], ""),
           ([[4, 2]], [4, None, 2], "The only child moves to the other side.")],
 trigger="“Mirror / flip a tree” → swap the two children of every node.",
 tests=[[[]], [[1]], [[1, 2, None, 3]], [[1, None, 2]], [[5, 4, 6, 3, None, None, 7]], [[0, 0, 0, 0]]],
 gen=[{"seed": 1201, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed")]},
      {"seed": 1202, "count": 1, "args": [tree(100000, 1, 9, "complete")]},
      {"seed": 1203, "count": 1, "args": [tree(30000, -1000000000, 1000000000, "random")]}],
 cross=cross_trees(111),
 ref="""
    public TreeNode invert(TreeNode root) {
        if (root == null) return null;
        TreeNode swap = root.left;
        root.left = root.right;
        root.right = swap;
        invert(root.left);
        invert(root.right);
        return root;
    }""",
 brute="""
    public TreeNode invert(TreeNode root) {
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();     // the same swap, driven by a queue
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            TreeNode swap = node.left;
            node.left = node.right;
            node.right = swap;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return root;
    }""")

prob(slug="same-tree", stage=0, title="Are These the Same Tree?", difficulty="Easy",
 whats="Compare two trees at once: a recursion with TWO arguments, stepping through both in step.",
 f=fn("sameTree", "boolean", ("TreeNode", "a"), ("TreeNode", "b")),
 statement="""
A deployment tool keeps the previous and the current configuration as trees and must tell whether anything changed at all.

Return `true` if the two trees have exactly the same shape and the same value at every matching position.
""", constraints=["0 <= number of nodes in each tree <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["If the two roots disagree, how much of the rest do you need to look at?",
        "If they agree, which two smaller questions are left?",
        "What are all the ways one side can run out before the other?"],
 trigger="“Do these two trees match?” → one recursion that walks both trees together.",
 examples=[([[9, 4, 15], [9, 4, 15]], True, "Same shape, same values."),
           ([[1, 2], [1, None, 2]], False, "The values are the same, but the 2 hangs on different sides."),
           ([[3, 1], [3, 2]], False, "")],
 tests=[[[], []], [[1], []], [[], [1]], [[1], [1]], [[2, 2], [2, None, 2]], [[1, 2, 3], [1, 2, 3]]],
 gen=[{"seed": 1301, "count": 1, "args": [tree(100000, 7, 7, "complete"), tree(100000, 7, 7, "complete")]},
      {"seed": 1302, "count": 1, "args": [tree(100000, 5, 5, "skewed", skewed="left"), tree(100000, 5, 5, "skewed", skewed="left")]},
      {"seed": 1303, "count": 1, "args": [tree(100000, 1, 2, "complete"), tree(100000, 1, 2, "complete")]},
      {"seed": 1304, "count": 1, "args": [tree(30000, -1000000000, 1000000000, "random"), tree(30000, -1000000000, 1000000000, "random")]}],
 cross=[{"seed": 121, "count": 90, "args": [treer(0, 12, 1, 2, "random"), treer(0, 12, 1, 2, "random")]},
        {"seed": 122, "count": 60, "args": [treer(0, 6, 1, 2, "random"), treer(0, 6, 1, 2, "random")]},
        {"seed": 123, "count": 50, "args": [treer(0, 10, 1, 1, "complete"), treer(0, 10, 1, 1, "complete")]},
        {"seed": 124, "count": 40, "args": [treer(0, 8, 1, 1, "skewed"), treer(0, 8, 1, 1, "skewed")]}],
 ref="""
    public boolean sameTree(TreeNode a, TreeNode b) {
        if (a == null || b == null) return a == b;   // both gone is a match, one gone is not
        if (a.val != b.val) return false;
        return sameTree(a.left, b.left) && sameTree(a.right, b.right);
    }""",
 brute="""
    public boolean sameTree(TreeNode a, TreeNode b) {
        ArrayDeque<TreeNode[]> pairs = new ArrayDeque<>();    // walk both trees with one queue of pairs
        pairs.add(new TreeNode[]{a, b});
        while (!pairs.isEmpty()) {
            TreeNode[] pair = pairs.poll();
            TreeNode x = pair[0], y = pair[1];
            if (x == null || y == null) {
                if (x != y) return false;
                continue;
            }
            if (x.val != y.val) return false;
            pairs.add(new TreeNode[]{x.left, y.left});
            pairs.add(new TreeNode[]{x.right, y.right});
        }
        return true;
    }""")

prob(slug="symmetric", stage=0, title="Is the Tree Symmetric?", difficulty="Easy",
 whats="Is the left subtree a mirror of the right one? The same two-argument recursion, but crossed over.",
 f=fn("isSymmetric", "boolean", ("TreeNode", "root")),
 statement="""
A pattern designer builds a motif as a tree and wants to know whether it is left-right symmetric, so that folding the picture down the middle would lay every node onto a matching one.

Return `true` if the tree reads the same way round as its own mirror image. An empty tree counts as symmetric.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Folding the picture puts the root's left child onto its right child. Which node does the left child's own left child land on?",
        "The previous rung compared two trees position by position. What changes if one of them has to be read mirrored?",
        "Which pairs of nodes do you end up comparing, and what makes a pair fine?"],
 trigger="“Is this tree a mirror of itself?” → compare left against right with the recursion crossed over.",
 examples=[([[4, 8, 8, None, 2, 2, None]], True, "Folding the picture lays the left 8 onto the right 8, and the two 2s onto each other."),
           ([[4, 8, 8, 2, None, 2, None]], False, "Both 2s hang on the left, so folding does not match them up."),
           ([[6]], True, "")],
 tests=[[[]], [[1, 2]], [[1, None, 2]], [[3, 3, 3]], [[5, 1, 1, 2, 3, 3, 2]], [[5, 1, 1, 2, 3, 2, 3]]],
 gen=[{"seed": 1401, "count": 1, "args": [tree(100000, 4, 4, "complete")]},
      {"seed": 1402, "count": 1, "args": [tree(100000, 1, 2, "complete")]},
      {"seed": 1403, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 1404, "count": 1, "args": [tree(30000, 1, 3, "random")]}],
 cross=cross_trees(131, 1, 2),
 ref="""
    public boolean isSymmetric(TreeNode root) {
        return root == null || mirror(root.left, root.right);
    }

    /** Is a a mirror image of b? Note which child is compared with which. */
    private boolean mirror(TreeNode a, TreeNode b) {
        if (a == null || b == null) return a == b;
        if (a.val != b.val) return false;
        return mirror(a.left, b.right) && mirror(a.right, b.left);
    }""",
 brute="""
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
    }""")

prob(slug="min-depth", stage=0, title="The Nearest Leaf", difficulty="Easy",
 whats="A node with ONE child is not a leaf, so the answer is not simply min(left, right).",
 f=fn("minDepth", "int", ("TreeNode", "root")),
 statement="""
An emergency exit plan is stored as a tree of corridors, and every leaf is an exit. From the entrance at the root, how few rooms do you have to pass through to reach the nearest exit?

Return the number of nodes on the shortest path from the root to a leaf, counting both ends. A leaf is a node with no children at all. An empty tree gives 0.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Write down what a leaf is, exactly. Is a node with one child a leaf?",
        "Take a node whose left side is empty. Is the shortest route through the left side really of length 0?",
        "So which children should actually be considered at a node, and what if there are none?"],
 trigger="“Shortest root-to-leaf route” → the same recursion as the height, but a missing child must not count as an exit.",
 examples=[([[9, 4, 12, None, None, 7]], 2, "The 4 is a leaf, so two rooms are enough."),
           ([[3, None, 6, None, 8]], 3, "The 3 and the 6 each have one child, so neither is an exit; the only exit is the 8."),
           ([[5, 2]], 2, "")],
 tests=[[[]], [[1]], [[1, 2, 3]], [[1, 2, None, 3]], [[7, None, 7, None, 7, None, 7]], [[4, 1, 9, None, 2]]],
 gen=[{"seed": 1501, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 1502, "count": 1, "args": [tree(100000, 1, 9, "skewed", skewed="right")]},
      {"seed": 1503, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 1504, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(141),
 ref="""
    public int minDepth(TreeNode root) {
        if (root == null) return 0;
        if (root.left == null) return 1 + minDepth(root.right);      // no exit lies that way
        if (root.right == null) return 1 + minDepth(root.left);
        return 1 + Math.min(minDepth(root.left), minDepth(root.right));
    }""",
 brute="""
    public int minDepth(TreeNode root) {
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();     // level by level: the first leaf found is the nearest
        if (root != null) queue.add(root);
        int depth = 0;
        while (!queue.isEmpty()) {
            depth++;
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                if (node.left == null && node.right == null) return depth;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return 0;
    }""")

prob(slug="path-sum-exists", stage=0, title="Is There a Path That Adds Up?", difficulty="Easy",
 whats="Pass the remaining total DOWN the recursion and check it at the leaves.",
 f=fn("hasPathSum", "boolean", ("TreeNode", "root"), ("int", "target")),
 statement="""
A delivery network is a tree of legs, each with a cost, and a customer has a budget they want to spend exactly, ending at a depot. Depots are the leaves.

Return `true` if some path from the root down to a leaf has values adding up to exactly `target`. An empty tree has no such path.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "-10^9 <= target <= 10^9"],
 hints=["Standing at the root, having spent its value, what question is left for the left subtree?",
        "A path has to finish at a leaf. Where exactly do you decide that the budget worked out?",
        "Values can be large and trees can be deep. What can go wrong with a running total in an int?"],
 trigger="“Is there a root-to-leaf path with property X?” → carry what is left of X down to the leaves.",
 examples=[([[8, 5, 13, 4, None, None, 2], 17], True, "8 + 5 + 4 is exactly 17."),
           ([[8, 5, 13, 4, None, None, 2], 21], False, "8 + 13 is 21 but stops halfway: the 13 is not a leaf."),
           ([[4, 6], 4], False, "The 4 is not a leaf, so on its own it is not a path.")],
 tests=[[[], 0], [[1], 1], [[1], 0], [[0, 0], 0], [[-3, -3, -3], -6], [[2, None, 3, None, 4], 9]],
 gen=[{"seed": 1601, "count": 1, "args": [tree(100000, 1, 1, "skewed", skewed="left"), K(100000)]},
      {"seed": 1602, "count": 1, "args": [tree(100000, 1, 1, "complete"), K(17)]},
      {"seed": 1603, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "random"), K(0)]},
      {"seed": 1604, "count": 1, "args": [tree(100000, -10, 10, "skewed"), K(0)]}],
 cross=[{"seed": 151, "count": 90, "args": [treer(0, 12, -3, 3, "random"), I(-6, 6)]},
        {"seed": 152, "count": 60, "args": [treer(0, 10, -3, 3, "skewed"), I(-6, 6)]},
        {"seed": 153, "count": 50, "args": [treer(0, 15, 1, 2, "complete"), I(1, 6)]},
        {"seed": 154, "count": 40, "args": [treer(1, 6, -2, 2, "random"), I(-4, 4)]}],
 ref="""
    public boolean hasPathSum(TreeNode root, int target) {
        return reaches(root, target);
    }

    /** Is there a path from here down to a leaf adding up to what is left? */
    private boolean reaches(TreeNode node, long left) {
        if (node == null) return false;
        left -= node.val;
        if (node.left == null && node.right == null) return left == 0;
        return reaches(node.left, left) || reaches(node.right, left);
    }""",
 brute="""
    public boolean hasPathSum(TreeNode root, int target) {
        List<Long> leafSums = new ArrayList<>();             // work out every root-to-leaf total, then look
        gather(root, 0, leafSums);
        return leafSums.contains((long) target);
    }

    private void gather(TreeNode node, long sum, List<Long> leafSums) {
        if (node == null) return;
        sum += node.val;
        if (node.left == null && node.right == null) {
            leafSums.add(sum);
            return;
        }
        gather(node.left, sum, leafSums);
        gather(node.right, sum, leafSums);
    }""")

prob(slug="balanced", stage=0, title="Is the Tree Balanced?", difficulty="Easy",
 whats="Return the height, or −1 to mean 'already out of balance', so one walk answers it instead of n walks.",
 f=fn("isBalanced", "boolean", ("TreeNode", "root")),
 statement="""
A cache is stored as a tree, and it only stays fast while it is balanced: at every single node, the two subtrees must differ in height by at most one.

Return `true` if that holds everywhere. An empty tree is balanced. There can be 10^5 nodes, so measuring every node's two heights from scratch is far too slow.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["The obvious method asks for a height at every node. How much of that work gets done over and over?",
        "While you are computing a node's height you already know both children's heights. What else could the same return value tell you?",
        "Once some node is out of balance, does anything above it still need measuring?"],
 trigger="“Check a height condition at every node” → have the height recursion carry the verdict too, so one pass does it.",
 examples=[([[10, 5, 14, 3, 8]], True, "The root's sides are 2 and 1 deep, and every node below is fine too."),
           ([[10, 5, None, 3, None, 1]], False, "The root has a chain of three on the left and nothing on the right."),
           ([[1]], True, "")],
 tests=[[[]], [[1, 2]], [[1, 2, 3]], [[1, 2, None, 3]], [[1, 2, 3, 4, None, None, 5]], [[4, 2, 7, 1, 3, 6, 9]]],
 # one skewed 10^5 tree is already enough to bury the brute, and three big cases keep the reference quick
 gen=[{"seed": 1701, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 1703, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 1704, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(161),
 ref="""
    public boolean isBalanced(TreeNode root) {
        return heightOrBroken(root) >= 0;
    }

    /** The height of this subtree, or -1 as soon as anything inside it is out of balance. */
    private int heightOrBroken(TreeNode node) {
        if (node == null) return 0;
        int left = heightOrBroken(node.left);
        if (left < 0) return -1;
        int right = heightOrBroken(node.right);
        if (right < 0) return -1;
        if (Math.abs(left - right) > 1) return -1;
        return 1 + Math.max(left, right);
    }""",
 brute="""
    public boolean isBalanced(TreeNode root) {
        // check the condition at every node on its own, measuring both heights from scratch each time
        boolean ok = true;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (Math.abs(height(node.left) - height(node.right)) > 1) ok = false;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return ok;
    }

    private int height(TreeNode node) {
        return node == null ? 0 : 1 + Math.max(height(node.left), height(node.right));
    }""")

prob(slug="diameter", stage=0, title="The Longest Route", difficulty="Easy",
 whats="The longest path through a node is left height + right height. The answer is NOT what the recursion returns, so keep it separately.",
 f=fn("diameter", "int", ("TreeNode", "root")),
 statement="""
A water network is a tree of pipes, and the engineers want the longest route in it: the number of pipes on the longest path between any two junctions, which need not pass through the pumping station at the root.

Return that number of edges. A tree with one node, or none, has a longest route of 0.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Every route has a highest node on it. What does the route look like on each side of that node?",
        "For a fixed highest node, how long is the best route through it, in terms of its two subtrees?",
        "A node's own recursion has to return something useful to its parent. Is that the same as the answer you want?"],
 trigger="“Longest path anywhere in a tree” → height recursion, with the best answer recorded on the side.",
 examples=[([[2, 7, 5, 1, 9, None, 6]], 4, "1 → 7 → 2 → 5 → 6 uses four pipes."),
           ([[3]], 0, "One junction, no pipes."),
           ([[1, 2, 3]], 2, "")],
 tests=[[[]], [[1, 2]], [[1, 2, None, 3]], [[1, None, 2, None, 3]], [[5, 3, 8, 1, None, None, 9, 2]], [[4, 2, 2, 1, 1, 1, 1]]],
 gen=[{"seed": 1801, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 1802, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 1803, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(171),
 ref="""
    private int best = 0;

    public int diameter(TreeNode root) {
        best = 0;
        height(root);
        return best;
    }

    /** Height of this subtree, recording the best route that turns around at this node on the way. */
    private int height(TreeNode node) {
        if (node == null) return 0;
        int left = height(node.left), right = height(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    }""",
 brute="""
    public int diameter(TreeNode root) {
        Map<TreeNode, Integer> height = new HashMap<>();     // every height worked out once, children first
        height.put(null, 0);
        List<TreeNode> order = deepestFirst(root);
        for (TreeNode node : order) height.put(node, 1 + Math.max(height.get(node.left), height.get(node.right)));
        int best = 0;
        for (TreeNode node : order) best = Math.max(best, height.get(node.left) + height.get(node.right));
        return best;
    }
""" + POSTORDER)

# ============================== Stage 2: level by level (BFS) ==============================
prob(slug="level-order", stage=1, title="Read the Tree Level by Level", difficulty="Medium",
 whats="A queue, taking exactly queue.size() nodes each round, which is one whole level.",
 f=fn("levelOrder", "List<List<Integer>>", ("TreeNode", "root")),
 statement="""
A file browser shows a folder tree one depth at a time, so the user sees the top folder, then everything one step in, then everything two steps in.

Return the values level by level, top level first, and inside each level from left to right. An empty tree gives an empty list.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Plain recursion dives all the way down one side first. What order do you actually want the nodes handled in?",
        "If you keep nodes waiting in a queue, in what order do their children arrive?",
        "How do you know where one level stops and the next begins?"],
 trigger="“Level by level / shortest number of steps in a tree” → a queue, one level per round.",
 examples=[([[12, 6, 18, None, 9, 15]], [[12], [6, 18], [9, 15]], "The root, then its two children, then the two grandchildren."),
           ([[7]], [[7]], ""),
           ([[]], [], "An empty tree has no levels.")],
 tests=[[[1, 2]], [[1, None, 2]], [[1, 2, 3, 4, 5, 6, 7]], [[1, 2, None, 3, None, 4]], [[0, 0, 0]], [[5, None, 4, 3]]],
 gen=[{"seed": 1901, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 1902, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 1903, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(181),
 ref="""
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();                      // exactly this many nodes make up the current level
            List<Integer> level = new ArrayList<>(waiting);
            while (waiting-- > 0) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            out.add(level);
        }
        return out;
    }""",
 brute="""
    public List<List<Integer>> levelOrder(TreeNode root) {
        return levels(root);
    }
""" + LEVELS_DFS)

prob(slug="level-averages", stage=1, title="Average of Each Level", difficulty="Easy",
 whats="The same level loop, but each level is reduced to one number (keep the sum in long).",
 f=fn("levelAverages", "double[]", ("TreeNode", "root")), compare="FLOAT",
 statement="""
A sensor network is laid out as a tree, and the dashboard shows the average reading at each distance from the gateway.

Return one average per level, top level first. An empty tree gives an empty array.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "an answer within 10^-5 of the correct average is accepted"],
 hints=["You already know how to take a level at a time. What do you do with the values once you have them?",
        "A level can hold a lot of large readings. What happens to a running total in an int?",
        "When do you divide, and by what?"],
 trigger="“One number per level” → the level loop, with the level folded into a single value.",
 examples=[([[10, 3, 8, None, 5, 2]], [10.0, 5.5, 3.5], "The levels are 10, then 3 and 8, then 5 and 2."),
           ([[4]], [4.0], ""),
           ([[]], [], "")],
 tests=[[[1, 2]], [[1, None, 2]], [[2, 1, 3]], [[1000000000, 1000000000, 1000000000]], [[-1000000000, 1000000000]], [[0]]],
 gen=[{"seed": 2001, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed")]},
      {"seed": 2002, "count": 1, "args": [tree(100000, 1000000000, 1000000000, "complete")]},
      {"seed": 2003, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "random")]}],
 cross=cross_trees(191, -1000000000, 1000000000),
 ref="""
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
    }""",
 brute="""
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
""" + LEVELS_DFS)

prob(slug="right-view", stage=1, title="The Tree From the Right", difficulty="Medium",
 whats="Only the last node of each level is visible.",
 f=fn("rightView", "List<Integer>", ("TreeNode", "root")),
 statement="""
A family tree is drawn on a wall and photographed from the right-hand side, so that at each generation only the person drawn furthest right can be seen.

Return the visible values, starting with the root's generation. An empty tree gives an empty list.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Which node of a given generation is the one that can be seen?",
        "The level loop hands you a whole level at a time. Which member of it do you want?",
        "What if a generation has only one person, drawn on the left?"],
 trigger="“What can you see from one side of a tree?” → the level loop, keeping one node per level.",
 examples=[([[9, 4, 6, None, 7, None, 2]], [9, 6, 2], "Each generation's rightmost member: 9, then 6, then 2."),
           ([[3, 1]], [3, 1], "The 1 is the only node of its generation, so it is also the rightmost."),
           ([[]], [], "")],
 tests=[[[1]], [[1, 2, None, 3]], [[1, None, 2, None, 3]], [[1, 2, 3]], [[4, 4, 4, 4]], [[7, 2, None, None, 5]]],
 gen=[{"seed": 2101, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 2102, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 2103, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(201),
 ref="""
    public List<Integer> rightView(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();
            for (int left = waiting; left > 0; left--) {
                TreeNode node = queue.poll();
                if (left == 1) out.add(node.val);            // the last one taken off this level
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return out;
    }""",
 brute="""
    public List<Integer> rightView(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        for (List<Integer> level : levels(root)) out.add(level.get(level.size() - 1));
        return out;
    }
""" + LEVELS_DFS)

prob(slug="zigzag", stage=1, title="Zigzag Down the Levels", difficulty="Medium",
 whats="Level order, with every second level read backwards (level 0 left to right).",
 f=fn("zigzag", "List<List<Integer>>", ("TreeNode", "root")),
 statement="""
A plotter draws a tree one level at a time and, to save travel, draws each level in the opposite direction to the one before: the top level left to right, the next right to left, and so on.

Return the values level by level in that order, starting with the root's level read left to right. An empty tree gives an empty list.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["How much of this is the ordinary level loop?",
        "Which levels come out the wrong way round, and how would you know which ones they are?",
        "Is there anything you have to change about the order children are put in the queue?"],
 trigger="“Alternating direction per level” → ordinary level order, reversing the odd levels.",
 examples=[([[5, 2, 8, 1, None, None, 9]], [[5], [8, 2], [1, 9]], "Level 0 reads left to right, level 1 right to left, level 2 left to right again."),
           ([[6]], [[6]], ""),
           ([[]], [], "")],
 tests=[[[1, 2]], [[1, None, 2]], [[1, 2, 3, 4, 5, 6, 7]], [[1, 2, None, 3]], [[0, 0, 0, 0]], [[9, 8, 7, None, 6]]],
 gen=[{"seed": 2201, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 2202, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 2203, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(211),
 ref="""
    public List<List<Integer>> zigzag(TreeNode root) {
        List<List<Integer>> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();
            List<Integer> level = new ArrayList<>(waiting);
            while (waiting-- > 0) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            if (out.size() % 2 == 1) Collections.reverse(level);     // every second level is drawn backwards
            out.add(level);
        }
        return out;
    }""",
 brute="""
    public List<List<Integer>> zigzag(TreeNode root) {
        List<List<Integer>> out = levels(root);
        for (int i = 1; i < out.size(); i += 2) Collections.reverse(out.get(i));
        return out;
    }
""" + LEVELS_DFS)

prob(slug="widest-level", stage=1, title="The Widest Level", difficulty="Medium",
 whats="Number the positions as in a full tree (children of i at 2i and 2i+1); a level's width is last − first + 1, so the gaps count.",
 f=fn("maxWidth", "long", ("TreeNode", "root")),
 statement="""
A tree is about to be drawn on paper, each level on its own line, with every node directly above the gap between its two children as if the tree were full. The printer needs the widest line.

The width of a level is the number of positions from its leftmost node to its rightmost one, counting the empty positions in between. Return the largest width over all levels; an empty tree has width 0.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "every level's width fits in a signed 64-bit integer"],
 hints=["Counting the nodes on a level is not the same as its width. What is being left out?",
        "If you give the root position 0 and say a node at position p has children at 2p and 2p+1, what is a level's width?",
        "Those numbers double every level. What can you subtract, once per level, to keep them small?"],
 trigger="“Width of a level, gaps included” → give nodes positions in a full tree and subtract the first of each level.",
 examples=[([[1, 3, 2, 5, None, None, 9, 8]], 4, "On the third level only 5 and 9 stand, but two empty positions sit between them."),
           ([[7]], 1, ""),
           ([[]], 0, "")],
 tests=[[[1, 2]], [[1, None, 2]], [[1, 2, 3]], [[1, 2, 3, 4, None, None, 7]], [[1, 2, None, 3, None, 4]], [[5, 5, 5, 5, 5, 5, 5]]],
 gen=[{"seed": 2301, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 2302, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 2303, "count": 1, "args": [tree(100000, 1, 9, "random", maxDepth=20)]},
      {"seed": 2304, "count": 1, "args": [tree(30000, 1, 9, "random", maxDepth=25)]}],
 cross=cross_trees(221),
 ref="""
    public long maxWidth(TreeNode root) {
        if (root == null) return 0;
        List<TreeNode> level = new ArrayList<>();
        List<Long> at = new ArrayList<>();
        level.add(root);
        at.add(0L);
        long best = 0;
        while (!level.isEmpty()) {
            long first = at.get(0);
            best = Math.max(best, at.get(at.size() - 1) - first + 1);
            List<TreeNode> nextLevel = new ArrayList<>();
            List<Long> nextAt = new ArrayList<>();
            for (int i = 0; i < level.size(); i++) {
                TreeNode node = level.get(i);
                long p = at.get(i) - first;                  // re-based, so the numbers cannot run away
                if (node.left != null) {
                    nextLevel.add(node.left);
                    nextAt.add(2 * p);
                }
                if (node.right != null) {
                    nextLevel.add(node.right);
                    nextAt.add(2 * p + 1);
                }
            }
            level = nextLevel;
            at = nextAt;
        }
        return best;
    }""",
 brute="""
    public long maxWidth(TreeNode root) {
        // keep each level as the full run of positions between its end nodes, gaps included, and measure that
        List<TreeNode> level = new ArrayList<>();
        if (root != null) level.add(root);
        long best = 0;
        while (!level.isEmpty()) {
            best = Math.max(best, level.size());
            List<TreeNode> next = new ArrayList<>(2 * level.size());
            for (TreeNode node : level) {
                next.add(node == null ? null : node.left);
                next.add(node == null ? null : node.right);
            }
            int from = 0, to = next.size();
            while (from < to && next.get(from) == null) from++;
            while (to > from && next.get(to - 1) == null) to--;
            level = new ArrayList<>(next.subList(from, to));
        }
        return best;
    }""")

# ============================== Stage 3: passing info up and down ==============================
prob(slug="good-nodes", stage=2, title="Nodes You Can See From the Root", difficulty="Medium",
 whats="Pass the largest value seen so far DOWN the recursion; a node is good when nothing on its root path beats it.",
 f=fn("goodNodes", "int", ("TreeNode", "root")),
 statement="""
A hiker walks from the summit at the root down any route. A viewpoint is worth marking if nothing passed on the way to it, including itself, is higher than it.

Count the nodes whose value is greater than or equal to every value on the path from the root down to them. The root always counts. An empty tree has none.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["To judge one node, how much of the tree do you actually need to know about?",
        "Walking downwards, what single number is worth carrying with you?",
        "What should that number be when you start, and how does it change as you step down?"],
 trigger="“Compare each node with its ancestors” → carry the running answer down instead of looking back up.",
 examples=[([[5, 2, 7, 5, 1, None, 9]], 4, "The root, the 7, the lower 5 (equal to the best on its route counts) and the 9."),
           ([[3]], 1, ""),
           ([[2, 9]], 2, "")],
 tests=[[[]], [[1]], [[1, 2, None, 3]], [[5, 4, 3, 2, 1]], [[1, 1, 1, 1]], [[3, 1, 4, None, 2]]],
 gen=[{"seed": 2401, "count": 1, "args": [tree(100000, 1, 9, "skewed")]},
      {"seed": 2402, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "skewed")]},
      {"seed": 2403, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete")]},
      {"seed": 2404, "count": 1, "args": [tree(100000, 1, 9, "random")]}],
 cross=cross_trees(231),
 ref="""
    public int goodNodes(TreeNode root) {
        return count(root, Long.MIN_VALUE);
    }

    /** How many good nodes are at or below this one, given the best value seen on the way here. */
    private int count(TreeNode node, long best) {
        if (node == null) return 0;
        int good = node.val >= best ? 1 : 0;
        long now = Math.max(best, node.val);
        return good + count(node.left, now) + count(node.right, now);
    }""",
 brute="""
    public int goodNodes(TreeNode root) {
        // the same idea driven by an explicit stack of (node, best so far) instead of by recursion
        int good = 0;
        ArrayDeque<Object[]> stack = new ArrayDeque<>();
        if (root != null) stack.push(new Object[]{root, (long) root.val});
        while (!stack.isEmpty()) {
            Object[] top = stack.pop();
            TreeNode node = (TreeNode) top[0];
            long best = (Long) top[1];
            if (node.val >= best) good++;
            long now = Math.max(best, node.val);
            if (node.left != null) stack.push(new Object[]{node.left, now});
            if (node.right != null) stack.push(new Object[]{node.right, now});
        }
        return good;
    }""")

prob(slug="root-to-leaf-numbers", stage=2, title="Add Up the Branch Numbers", difficulty="Medium",
 whats="Carry the number built so far down the recursion: cur * 10 + digit.",
 f=fn("sumNumbers", "long", ("TreeNode", "root")),
 statement="""
A phone menu is a tree and every node holds one digit. Reading the digits from the root down to a leaf spells out an extension number, and the switchboard wants all of them added together.

Return the total of every root-to-leaf number. An empty tree gives 0.
""", constraints=["0 <= number of nodes <= 2 * 10^4", "0 <= node value <= 9",
                  "at most 18 nodes lie on any root-to-leaf path", "the total fits in a signed 64-bit integer"],
 hints=["Reading 4 then 9 then 5 gives 495. How do you get from the 49 you had to the 495 you want?",
        "So what is worth passing down to a child?",
        "Where in the walk does a finished number get added to the total?"],
 trigger="“Each root-to-leaf path spells something out” → build it on the way down, use it at the leaf.",
 examples=[([[4, 9, 7, None, 5]], 542, "The branches spell 495 and 47."),
           ([[6]], 6, ""),
           ([[1, 0]], 10, "A zero is just another digit.")],
 tests=[[[]], [[0]], [[0, 0]], [[9, 9, 9]], [[1, 2, 3, 4, 5, 6, 7]], [[5, None, 6, None, 7]]],
 gen=[{"seed": 2501, "count": 1, "args": [tree(16383, 0, 9, "complete")]},
      {"seed": 2502, "count": 1, "args": [tree(10000, 0, 9, "random", maxDepth=14)]},
      {"seed": 2503, "count": 1, "args": [tree(1023, 1, 9, "complete")]},
      {"seed": 2504, "count": 1, "args": [tree(4000, 0, 9, "random", maxDepth=12)]}],
 cross=[{"seed": 241, "count": 90, "args": [treer(0, 15, 0, 9, "random")]},
        {"seed": 242, "count": 60, "args": [treer(0, 10, 0, 9, "skewed")]},
        {"seed": 243, "count": 50, "args": [treer(0, 15, 0, 9, "complete")]},
        {"seed": 244, "count": 40, "args": [treer(1, 7, 1, 9, "random")]}],
 ref="""
    public long sumNumbers(TreeNode root) {
        return total(root, 0);
    }

    /** The total of every number spelled out from here down, given the digits already read. */
    private long total(TreeNode node, long sofar) {
        if (node == null) return 0;
        long here = sofar * 10 + node.val;
        if (node.left == null && node.right == null) return here;
        return total(node.left, here) + total(node.right, here);
    }""",
 brute="""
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
    }""")

prob(slug="path-sum-count", stage=2, title="Count the Downward Paths", difficulty="Medium",
 whats="Prefix sums along the current root path in a hashmap, with each node's entry removed again on the way back up.",
 f=fn("countPathSums", "long", ("TreeNode", "root"), ("long", "target")),
 statement="""
An audit follows chains of transfers down a tree of accounts. A chain may start at any account and must keep going downwards, and the auditors want to know how many such chains move exactly `target` in total.

Count the downward paths — any node down to any of its descendants, including single nodes — whose values add up to `target`. There can be 10^5 accounts, so trying every start separately is too slow.
""", constraints=["0 <= number of nodes <= 10^5", "-1000 <= node value <= 1000",
                  "-10^9 <= target <= 10^9", "the count can exceed what an int holds"],
 hints=["Fix the deepest node of a path. Where can the path have started?",
        "Along the route from the root to this node, what would you need to know about the running totals above you?",
        "A hashmap of those totals helps, but the route changes as you walk. What has to happen when you step back up?"],
 trigger="“Count paths with a given sum” → prefix sums in a map, added when you step down and removed when you step back.",
 examples=[([[8, 4, 9, 3, 2, None, 7], 7], 2, "The chain 4 → 3, and the single account 7."),
           ([[5], 5], 1, "A single node counts as a chain."),
           ([[1, 1, 1], 1], 3, "Each of the three accounts on its own.")],
 tests=[[[], 0], [[0], 0], [[0, 0], 0], [[1, -1], 0], [[2, None, -2], 0], [[1000, 1000], 2000]],
 gen=[{"seed": 2601, "count": 1, "args": [tree(100000, 0, 0, "skewed"), K(0)]},
      {"seed": 2602, "count": 1, "args": [tree(100000, -5, 5, "skewed"), K(0)]},
      {"seed": 2603, "count": 1, "args": [tree(100000, -5, 5, "random"), K(0)]},
      {"seed": 2604, "count": 1, "args": [tree(100000, -3, 3, "complete"), K(3)]}],
 cross=[{"seed": 251, "count": 90, "args": [treer(0, 12, -3, 3, "random"), I(-5, 5)]},
        {"seed": 252, "count": 60, "args": [treer(0, 10, -2, 2, "skewed"), I(-4, 4)]},
        {"seed": 253, "count": 50, "args": [treer(0, 15, -1, 1, "complete"), I(-2, 2)]},
        {"seed": 254, "count": 40, "args": [treer(1, 7, 0, 1, "random"), I(0, 3)]}],
 ref="""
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
    }""",
 brute="""
    public long countPathSums(TreeNode root, long target) {
        long total = 0;
        for (TreeNode start : allNodes(root)) total += downwards(start, 0, target);   // try every start node
        return total;
    }

    private long downwards(TreeNode node, long sum, long target) {
        if (node == null) return 0;
        sum += node.val;
        return (sum == target ? 1 : 0) + downwards(node.left, sum, target) + downwards(node.right, sum, target);
    }
""" + ALL_NODES)

prob(slug="lowest-common-ancestor", stage=2, title="Where Two Paths Meet", difficulty="Medium",
 whats="If the two nodes come back from different sides, this node is the meeting point; otherwise pass the answer up.",
 f=fn("lca", "int", ("TreeNode", "root"), ("int", "p"), ("int", "q")),
 statement="""
A company's reporting lines form a tree, and two employees need a decision made. It has to be taken by the most junior manager who has both of them somewhere below, counting an employee as being below themselves.

All values in the tree are different, and `p` and `q` are both in it. Return the value of the deepest node that has both of them in its own subtree. `p` and `q` may be the same employee.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the node values are all different", "p and q are values in the tree"],
 hints=["Suppose one of them turns up in the left subtree and the other in the right. What does that make the current node?",
        "What should a subtree report upwards when it contains neither, or only one, of them?",
        "What if one of the two is an ancestor of the other?"],
 trigger="“Deepest node with both of these below it” → report finds upwards and stop where the two sides meet.",
 examples=[([[20, 8, 30, 4, 12, None, 35], 4, 12], 8, "Both sit under the 8, on different sides of it."),
           ([[20, 8, 30, 4, 12, None, 35], 8, 4], 8, "One is above the other, so it is the answer itself."),
           ([[20, 8, 30, 4, 12, None, 35], 12, 12], 12, "The two may be the same employee.")],
 tests=[[[1], 1, 1], [[2, 1], 1, 2], [[3, 1, 4], 1, 4], [[5, 3, None, 2], 2, 3], [[7, None, 8, None, 9], 9, 8], [[10, 5, 15, None, 6], 6, 15]],
 gen=[{"seed": 2701, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed", distinct=True), tval(0, 1), tval(0, 1)]},
      {"seed": 2702, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete", distinct=True), tval(0, 1), tval(0, 1)]},
      {"seed": 2703, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "random", distinct=True), tval(0, 1), tval(0, 1)]}],
 cross=[{"seed": 261, "count": 90, "args": [treer(1, 15, 1, 100, "random", distinct=True), tval(0, 1), tval(0, 1)]},
        {"seed": 262, "count": 60, "args": [treer(1, 10, 1, 100, "skewed", distinct=True), tval(0, 1), tval(0, 1)]},
        {"seed": 263, "count": 50, "args": [treer(1, 15, 1, 100, "complete", distinct=True), tval(0, 1), tval(0, 1)]},
        {"seed": 264, "count": 40, "args": [treer(1, 5, 1, 50, "random", distinct=True), tval(0, 1), tval(0, 1)]}],
 ref="""
    public int lca(TreeNode root, int p, int q) {
        return meet(root, p, q).val;
    }

    /** Either of the two if this subtree holds just one, the meeting point if it holds both, else null. */
    private TreeNode meet(TreeNode node, int p, int q) {
        if (node == null) return null;
        if (node.val == p || node.val == q) return node;     // an ancestor of the other counts as the answer
        TreeNode left = meet(node.left, p, q), right = meet(node.right, p, q);
        if (left != null && right != null) return node;      // one came from each side
        return left != null ? left : right;
    }""",
 brute="""
    public int lca(TreeNode root, int p, int q) {
        // walk up from each of them instead: the first node of q's line that p's line also has is the answer
        Map<TreeNode, TreeNode> parent = parents(root);
        TreeNode pNode = null, qNode = null;
        for (TreeNode node : allNodes(root)) {
            if (node.val == p) pNode = node;
            if (node.val == q) qNode = node;
        }
        Set<TreeNode> pLine = new HashSet<>();
        for (TreeNode at = pNode; at != null; at = parent.get(at)) pLine.add(at);
        for (TreeNode at = qNode; at != null; at = parent.get(at)) if (pLine.contains(at)) return at.val;
        return root.val;
    }
""" + PARENTS)

prob(slug="max-path-sum", stage=2, title="The Richest Route", difficulty="Hard",
 whats="Return the best ONE-sided total upwards, but score the answer with both sides joined through the node.",
 f=fn("maxPathSum", "long", ("TreeNode", "root")),
 statement="""
A tree of trade routes has a profit, possibly negative, written at every junction. A trader may follow any path through the network, turning around at most once, and collects the profit of every junction on it.

Return the largest total available. A path has to contain at least one junction, so a tree of nothing but losses still has an answer.
""", constraints=["1 <= number of nodes <= 10^5", "-1000 <= node value <= 1000"],
 hints=["Every path has a highest junction. What do the two halves hanging off it look like?",
        "A subtree has to report something to its parent. Can that report be a path that already turned around?",
        "What should a subtree report when everything in it loses money?"],
 trigger="“Best path through a tree” → return the best one-sided total, score the turn separately.",
 examples=[([[-4, 7, 6, None, None, 2, 9]], 18, "7 → −4 → 6 → 9 gives 18, better than staying on the right side for 17."),
           ([[-9]], -9, "A single junction is a path, even a loss."),
           ([[3, -8, 4]], 7, "Leaving the −8 out is better: 3 + 4.")],
 tests=[[[1]], [[-1, -2, -3]], [[0, 0]], [[-10, 9, 20, None, None, 15, 7]], [[2, -1]], [[-2, -1]]],
 gen=[{"seed": 2801, "count": 1, "args": [tree(100000, -1000, 1000, "skewed")]},
      {"seed": 2802, "count": 1, "args": [tree(100000, -1000, 1000, "complete")]},
      {"seed": 2803, "count": 1, "args": [tree(100000, -1000, 1000, "random")]},
      {"seed": 2804, "count": 1, "args": [tree(100000, -5, -5, "skewed", skewed="left")]}],
 cross=[{"seed": 271, "count": 90, "args": [treer(1, 15, -9, 9, "random")]},
        {"seed": 272, "count": 60, "args": [treer(1, 10, -9, 9, "skewed")]},
        {"seed": 273, "count": 50, "args": [treer(1, 15, -9, 9, "complete")]},
        {"seed": 274, "count": 40, "args": [treer(1, 6, -3, 0, "random")]}],
 ref="""
    private long best;

    public long maxPathSum(TreeNode root) {
        best = Long.MIN_VALUE;
        oneSided(root);
        return best;
    }

    /** The best total of a path that starts at this node and only goes down, or 0 for "take nothing". */
    private long oneSided(TreeNode node) {
        if (node == null) return 0;
        long left = Math.max(0, oneSided(node.left));        // a losing side is better left out
        long right = Math.max(0, oneSided(node.right));
        best = Math.max(best, node.val + left + right);      // the path that turns around here
        return node.val + Math.max(left, right);
    }""",
 brute="""
    public long maxPathSum(TreeNode root) {
        Map<TreeNode, Long> down = new HashMap<>();          // best downward total from each node, children first
        down.put(null, 0L);
        List<TreeNode> order = deepestFirst(root);
        for (TreeNode node : order)
            down.put(node, node.val + Math.max(0, Math.max(down.get(node.left), down.get(node.right))));
        long best = Long.MIN_VALUE;
        for (TreeNode node : order)
            best = Math.max(best, node.val + Math.max(0, down.get(node.left)) + Math.max(0, down.get(node.right)));
        return best;
    }
""" + POSTORDER)

# ============================== Stage 4: binary search trees ==============================
prob(slug="bst-validate", stage=3, title="Is It Really a Search Tree?", difficulty="Medium",
 whats="Pass the allowed (low, high) range down; comparing a node only with its own children is the classic trap.",
 f=fn("isValidBST", "boolean", ("TreeNode", "root")),
 statement="""
An index is stored as a tree that is supposed to be a binary search tree: everything in a node's left subtree is smaller than it, everything in its right subtree is bigger, and no two values are equal. A bad insert can break that deeper down without breaking it between any parent and child.

Return `true` if the whole tree really is a binary search tree. An empty tree is one.
""", constraints=["0 <= number of nodes <= 10^5",
                  "-2147483648 <= node value <= 2147483647",
                  "values must be strictly smaller / strictly larger, so equal values are not allowed"],
 hints=["Checking each node against its two children is not enough. Can you draw a small tree where every such check passes but the tree is still wrong?",
        "A node deep on the left of the root is still bounded by the root. What exactly bounds it?",
        "What are those bounds at the root, and how do they change when you step left or right? Watch the extremes of int."],
 trigger="“Is every node in the right place, not just next to the right ones?” → push a permitted range down the tree.",
 examples=[([[20, 10, 30, 5, 15, 25, 35]], True, ""),
           ([[20, 10, 30, 5, 25]], False, "Every parent and child are in order, but the 25 sits in the left subtree of 20 and is bigger than it."),
           ([[5, 5]], False, "Equal values are not allowed.")],
 tests=[[[]], [[2, 1]], [[2, None, 1]], [[2147483647]], [[-2147483648, None, 2147483647]], [[10, 5, 15, None, None, 6, 20]]],
 gen=[{"seed": 2901, "count": 1, "args": [bst(100000, -2147483648, 2147483647, "random")]},
      {"seed": 2902, "count": 1, "args": [bst(100000, -2147483648, 2147483647, "skewed")]},
      {"seed": 2903, "count": 1, "args": [tree(100000, -2147483648, 2147483647, "random", distinct=True)]},
      {"seed": 2904, "count": 1, "args": [tree(100000, 1, 9, "complete")]}],
 cross=[{"seed": 281, "count": 60, "args": [bstr(0, 15, 1, 1000, "random")]},
        {"seed": 282, "count": 40, "args": [bstr(0, 12, 1, 1000, "skewed")]},
        {"seed": 283, "count": 70, "args": [treer(0, 12, 1, 60, "random", distinct=True)]},
        {"seed": 284, "count": 50, "args": [treer(0, 10, 1, 4, "random")]},
        {"seed": 285, "count": 40, "args": [treer(0, 15, 1, 3, "complete")]}],
 ref="""
    public boolean isValidBST(TreeNode root) {
        return inside(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    /** Is every value in this subtree strictly between low and high? */
    private boolean inside(TreeNode node, long low, long high) {
        if (node == null) return true;
        if (node.val <= low || node.val >= high) return false;
        return inside(node.left, low, node.val) && inside(node.right, node.val, high);
    }""",
 brute="""
    public boolean isValidBST(TreeNode root) {
        List<Integer> seen = new ArrayList<>();               // in a search tree, an inorder walk comes out sorted
        inorder(root, seen);
        for (int i = 1; i < seen.size(); i++) if (seen.get(i - 1) >= seen.get(i)) return false;
        return true;
    }

    private void inorder(TreeNode node, List<Integer> seen) {
        if (node == null) return;
        inorder(node.left, seen);
        seen.add(node.val);
        inorder(node.right, seen);
    }""")

prob(slug="bst-kth", stage=3, title="The k-th Smallest Key", difficulty="Medium",
 whats="An inorder walk of a search tree comes out sorted, so stop at the k-th node it visits.",
 f=fn("kthSmallest", "int", ("TreeNode", "root"), ("int", "k")),
 statement="""
A leaderboard is kept as a binary search tree of scores, and the organisers want the `k`-th lowest score without rebuilding anything.

Return the `k`-th smallest value in the tree, counting from 1. The tree is a valid binary search tree with all values different, and `k` is never larger than the number of nodes.
""", constraints=["1 <= number of nodes <= 10^5", "1 <= k <= number of nodes",
                  "-10^9 <= node value <= 10^9", "the tree is a binary search tree with distinct values"],
 hints=["In what order would you have to visit the nodes for the values to come out smallest first?",
        "Which subtree holds all the values smaller than the root?",
        "Do you have to finish the walk to answer?"],
 trigger="“k-th smallest / sorted order in a BST” → walk it inorder and count.",
 examples=[([[20, 10, 30, 5, 15, 25, 35], 3], 15, "In order the scores read 5, 10, 15, 20, 25, 30, 35."),
           ([[8], 1], 8, ""),
           ([[8, 3], 1], 3, "")],
 tests=[[[2, 1], 2], [[2, None, 3], 1], [[5, 3, 8, 1], 1], [[5, 3, 8, 1], 4], [[1], 1], [[10, 5, 15, None, None, 12, 20], 4]],
 gen=[{"seed": 3001, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "random"), I(1, 100000)]},
      {"seed": 3002, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "skewed"), I(1, 100000)]},
      {"seed": 3003, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "random"), K(1)]},
      {"seed": 3004, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "skewed", skewed="left"), K(100000)]}],
 cross=[{"seed": 291, "count": 90, "args": [bstr(1, 15, 1, 1000, "random"), I(1, 1)]},
        {"seed": 292, "count": 60, "args": [bstr(5, 15, 1, 1000, "random"), I(1, 5)]},
        {"seed": 293, "count": 50, "args": [bstr(3, 12, 1, 1000, "skewed"), I(1, 3)]},
        {"seed": 294, "count": 40, "args": [bstr(10, 15, 1, 1000, "random"), I(1, 10)]}],
 ref="""
    private int seen;
    private int answer;

    public int kthSmallest(TreeNode root, int k) {
        seen = 0;
        answer = 0;
        walk(root, k);
        return answer;
    }

    private void walk(TreeNode node, int k) {
        if (node == null || seen >= k) return;
        walk(node.left, k);                                  // everything smaller comes first
        if (++seen == k) answer = node.val;
        walk(node.right, k);
    }""",
 brute="""
    public int kthSmallest(TreeNode root, int k) {
        List<Integer> sorted = new ArrayList<>();            // write the whole tree out in order, then index it
        inorder(root, sorted);
        return sorted.get(k - 1);
    }

    private void inorder(TreeNode node, List<Integer> out) {
        if (node == null) return;
        inorder(node.left, out);
        out.add(node.val);
        inorder(node.right, out);
    }""")

prob(slug="bst-insert", stage=3, title="Insert Into a Search Tree", difficulty="Medium",
 whats="Walk down left or right until the spot is empty, and hang the new leaf there.",
 f=fn("insert", "TreeNode", ("TreeNode", "root"), ("int", "val")),
 statement="""
A price index is a binary search tree and a new price arrives. It must be filed without moving any node that is already there: follow the comparisons down from the root and hang the newcomer where the search for it ran out.

Return the root of the tree with `val` added as a new leaf at exactly that position. `val` is not in the tree already, and inserting into an empty tree makes it the root.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the tree is a binary search tree with distinct values", "val is not already in the tree"],
 hints=["If you searched for `val` in this tree, where would the search stop?",
        "What do you have to be holding when you notice the next step is into nothing?",
        "What if there is no tree at all yet?"],
 trigger="“Add a key to a BST without reshaping it” → walk the search path and attach a leaf at its end.",
 examples=[([[20, 10, 30, None, 15], 25], [20, 10, 30, None, 15, 25], "25 goes right of 20, then left of 30, where the search stops."),
           ([[], 7], [7], "The newcomer becomes the root."),
           ([[4], 2], [4, 2], "")],
 tests=[[[5], 9], [[5, 3], 4], [[5, None, 8], 6], [[10, 5, 15], 1], [[10, 5, 15], 20], [[2, 1, 3], 0]],
 gen=[{"seed": 3101, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "random"), tval(0, 0, min=-1000000000, max=1000000000)]},
      {"seed": 3102, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "skewed"), tval(0, 0, min=-1000000000, max=1000000000)]},
      {"seed": 3103, "count": 1, "args": [bst(30000, -1000000000, 1000000000, "random"), tval(0, 0, min=-1000000000, max=1000000000)]}],
 cross=[{"seed": 301, "count": 90, "args": [bstr(0, 15, 1, 100, "random"), tval(0, 0, min=1, max=100)]},
        {"seed": 302, "count": 60, "args": [bstr(0, 12, 1, 100, "skewed"), tval(0, 0, min=1, max=100)]},
        {"seed": 303, "count": 50, "args": [bstr(0, 8, 1, 30, "random"), tval(0, 0, min=1, max=30)]},
        {"seed": 304, "count": 40, "args": [bstr(1, 5, 1, 20, "random"), tval(0, 0, min=1, max=20)]}],
 ref="""
    public TreeNode insert(TreeNode root, int val) {
        TreeNode fresh = new TreeNode(val);
        if (root == null) return fresh;
        TreeNode at = root;
        while (true) {
            if (val < at.val) {
                if (at.left == null) {
                    at.left = fresh;
                    return root;
                }
                at = at.left;
            } else {
                if (at.right == null) {
                    at.right = fresh;
                    return root;
                }
                at = at.right;
            }
        }
    }""",
 brute="""
    public TreeNode insert(TreeNode root, int val) {
        if (root == null) return new TreeNode(val);          // the same walk, written as a recursion
        if (val < root.val) root.left = insert(root.left, val);
        else root.right = insert(root.right, val);
        return root;
    }""")

prob(slug="bst-delete", stage=3, title="Delete From a Search Tree", difficulty="Medium",
 whats="Three cases; a node with two children takes its in-order successor's value, which is then deleted from the right subtree.",
 f=fn("delete", "TreeNode", ("TreeNode", "root"), ("int", "key")),
 statement="""
A booking system keeps its slots in a binary search tree and one slot is cancelled.

Remove the node holding `key` and return the root. A leaf simply goes; a node with one child is replaced by that child. To make the answer unique, a node with two children takes the value of its in-order successor — the smallest value in its right subtree — and that successor is then deleted from the right subtree. If `key` is not in the tree, nothing changes.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the tree is a binary search tree with distinct values"],
 hints=["How many children can the doomed node have, and which of those cases are easy?",
        "When both children exist you cannot just promote one of them. Which value could sit there without breaking the order?",
        "Once that value has been copied up, what is left to tidy away, and where?"],
 trigger="“Delete a key from a BST” → leaf, one child, or swap with the in-order successor.",
 examples=[([[20, 10, 30, 5, 15, 25, 35], 20], [25, 10, 30, 5, 15, None, 35],
            "20 has two children, so it takes its successor 25, and that 25 is removed from the right subtree."),
           ([[7, 3], 3], [7], "A leaf just goes."),
           ([[7, 3], 9], [7, 3], "The key is not there, so nothing changes.")],
 tests=[[[], 1], [[5], 5], [[5, 3], 5], [[5, None, 8], 5], [[10, 5, 15, None, 7], 10], [[10, 5, 15, 3, None, None, 20], 5]],
 gen=[{"seed": 3201, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "random"), tval(0, 0.8, min=-1000000000, max=1000000000)]},
      {"seed": 3202, "count": 1, "args": [bst(100000, -1000000000, 1000000000, "skewed"), tval(0, 0.8, min=-1000000000, max=1000000000)]},
      {"seed": 3203, "count": 1, "args": [bst(30000, -1000000000, 1000000000, "random"), tval(0, 1)]}],
 cross=[{"seed": 311, "count": 90, "args": [bstr(0, 15, 1, 40, "random"), tval(0, 0.8, min=1, max=40)]},
        {"seed": 312, "count": 60, "args": [bstr(0, 12, 1, 40, "skewed"), tval(0, 0.8, min=1, max=40)]},
        {"seed": 313, "count": 50, "args": [bstr(1, 8, 1, 15, "random"), tval(0, 1)]},
        {"seed": 314, "count": 40, "args": [bstr(1, 6, 1, 10, "random"), tval(0, 0.5, min=1, max=10)]}],
 ref="""
    public TreeNode delete(TreeNode root, int key) {
        if (root == null) return null;
        if (key < root.val) {
            root.left = delete(root.left, key);
        } else if (key > root.val) {
            root.right = delete(root.right, key);
        } else if (root.left == null) {
            return root.right;                               // no left child: the right one takes its place
        } else if (root.right == null) {
            return root.left;
        } else {
            TreeNode successor = root.right;                 // smallest value on the right
            while (successor.left != null) successor = successor.left;
            root.val = successor.val;
            root.right = delete(root.right, successor.val);
        }
        return root;
    }""",
 brute="""
    public TreeNode delete(TreeNode root, int key) {
        // the same three cases, found and rewired with an explicit parent instead of by recursion
        TreeNode guard = new TreeNode(0);
        guard.left = root;
        TreeNode parent = guard, node = root;
        boolean onLeft = true;
        while (node != null && node.val != key) {
            parent = node;
            if (key < node.val) {
                node = node.left;
                onLeft = true;
            } else {
                node = node.right;
                onLeft = false;
            }
        }
        if (node == null) return guard.left;
        if (node.left != null && node.right != null) {
            TreeNode successorParent = node, successor = node.right;
            while (successor.left != null) {
                successorParent = successor;
                successor = successor.left;
            }
            node.val = successor.val;
            if (successorParent == node) successorParent.right = successor.right;
            else successorParent.left = successor.right;
            return guard.left;
        }
        TreeNode child = node.left != null ? node.left : node.right;
        if (onLeft) parent.left = child;
        else parent.right = child;
        return guard.left;
    }""")

prob(slug="sorted-to-bst", stage=3, title="Build a Balanced Search Tree", difficulty="Easy",
 whats="The middle value becomes the root, and each half becomes a subtree the same way.",
 f=fn("sortedToBST", "TreeNode", ("int[]", "sorted")),
 statement="""
A sorted list of station codes has to be turned into a lookup tree that is as shallow as possible, so that every search takes about the same number of steps.

Build a binary search tree from the ascending values. To make the answer unique: the root of a stretch is always the element at index `(lo + hi) / 2`, which for an even number of elements is the left of the two middles. Return the root; an empty list gives an empty tree.
""", constraints=["0 <= sorted.length <= 10^5", "-10^9 <= sorted[i] <= 10^9",
                  "sorted is strictly increasing"],
 hints=["For the tree to be as shallow as it can be, how many values should end up on each side of the root?",
        "Once the root is chosen, what is left to do and how is it the same problem again?",
        "With an even number of values there are two candidates for the middle. Which does `(lo + hi) / 2` give you?"],
 trigger="“Balanced tree from sorted data” → take the middle as the root and repeat on both halves.",
 examples=[([[1, 4, 9, 16, 25]], [9, 1, 16, None, 4, None, 25], "Index (0 + 4) / 2 = 2 holds the 9, so that is the root."),
           ([[3]], [3], ""),
           ([[3, 8]], [3, None, 8], "With two values (0 + 1) / 2 = 0, so the left one is the root.")],
 tests=[[[]], [[1, 2]], [[1, 2, 3]], [[1, 2, 3, 4]], [[-5, 0, 5]], [[7, 8, 9, 10, 11, 12]]],
 gen=[{"seed": 3301, "count": 1, "args": [arr(100000, -1000000000, 1000000000, sorted=True, distinct=True)]},
      {"seed": 3302, "count": 1, "args": [arr(99999, -1000000000, 1000000000, sorted=True, distinct=True)]},
      {"seed": 3303, "count": 1, "args": [arr(65536, -1000000000, 1000000000, sorted=True, distinct=True)]},
      {"seed": 3304, "count": 1, "args": [arr(2, -5, 5, sorted=True, distinct=True)]}],
 cross=[{"seed": 321, "count": 150, "args": [arrr(0, 15, 1, 1000, sorted=True, distinct=True)]},
        {"seed": 322, "count": 100, "args": [arrr(0, 6, 1, 100, sorted=True, distinct=True)]}],
 ref="""
    public TreeNode sortedToBST(int[] sorted) {
        return build(sorted, 0, sorted.length - 1);
    }

    /** The tree for sorted[lo..hi], rooted at the left of the two middles. */
    private TreeNode build(int[] sorted, int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2;
        TreeNode node = new TreeNode(sorted[mid]);
        node.left = build(sorted, lo, mid - 1);
        node.right = build(sorted, mid + 1, hi);
        return node;
    }""",
 brute="""
    public TreeNode sortedToBST(int[] sorted) {
        // the same split, driven by a stack of stretches still to be built
        if (sorted.length == 0) return null;
        TreeNode root = new TreeNode(sorted[(sorted.length - 1) / 2]);
        ArrayDeque<Object[]> todo = new ArrayDeque<>();      // {node, lo, hi} with the node's value already set
        todo.push(new Object[]{root, 0, sorted.length - 1});
        while (!todo.isEmpty()) {
            Object[] job = todo.pop();
            TreeNode node = (TreeNode) job[0];
            int lo = (Integer) job[1], hi = (Integer) job[2], mid = (lo + hi) / 2;
            if (lo <= mid - 1) {
                node.left = new TreeNode(sorted[(lo + mid - 1) / 2]);
                todo.push(new Object[]{node.left, lo, mid - 1});
            }
            if (mid + 1 <= hi) {
                node.right = new TreeNode(sorted[(mid + 1 + hi) / 2]);
                todo.push(new Object[]{node.right, mid + 1, hi});
            }
        }
        return root;
    }""")

# ============================== Stage 5: building & reshaping ==============================
prob(slug="build-pre-in", stage=4, title="Rebuild From Two Walks", difficulty="Medium",
 whats="Preorder's first value is the root; finding it in inorder splits the two subtrees, and a value → index map makes that instant.",
 f=fn("buildPreIn", "TreeNode", ("int[]", "preorder"), ("int[]", "inorder")),
 statement="""
A backup stored a tree twice: once visiting each node before its children, and once visiting the left subtree, then the node, then the right subtree. The tree itself was lost.

All values are different. Rebuild the tree and return its root. The two arrays describe the same tree, so the answer is unique. There can be 10^5 nodes, so searching the inorder array again at every step is too slow.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the node values are all different",
                  "preorder and inorder are two walks of one and the same tree"],
 hints=["Which node does the preorder array tell you about straight away?",
        "Once you know the root, what does its place in the inorder array tell you about the rest?",
        "How many values are in the left subtree, and where does that leave the right one in each array?"],
 trigger="“Rebuild a tree from two traversals” → take the root from preorder and split inorder around it.",
 examples=[([[7, 3, 1, 5, 9], [1, 3, 5, 7, 9]], [7, 3, 9, 1, 5],
            "Preorder starts with the root 7; in the inorder walk, 1, 3, 5 come before it and 9 after it."),
           ([[2], [2]], [2], ""),
           ([[1, 2], [2, 1]], [1, 2], "The 2 comes before the 1 in the inorder walk, so it is the left child.")],
 tests=[[[], []], [[1, 2], [1, 2]], [[3, 2, 1], [1, 2, 3]], [[1, 2, 3], [1, 2, 3]], [[5, 4, 6], [4, 5, 6]], [[1, 2, 3, 4], [2, 1, 4, 3]]],
 gen=[{"seed": 3401, "count": 1, "args": [trav("preorder", 100000, -1000000000, 1000000000, 701, "skewed"),
                                          trav("inorder", 100000, -1000000000, 1000000000, 701, "skewed")]},
      {"seed": 3402, "count": 1, "args": [trav("preorder", 100000, -1000000000, 1000000000, 702, "random"),
                                          trav("inorder", 100000, -1000000000, 1000000000, 702, "random")]},
      {"seed": 3403, "count": 1, "args": [trav("preorder", 100000, -1000000000, 1000000000, 703, "complete"),
                                          trav("inorder", 100000, -1000000000, 1000000000, 703, "complete")]},
      {"seed": 3404, "count": 1, "args": [trav("preorder", 100000, -1000000000, 1000000000, 704, "skewed"),
                                          trav("inorder", 100000, -1000000000, 1000000000, 704, "skewed")]}],
 # one tree per spec, so the crosscheck set is many small specs rather than many cases of one
 cross=[{"seed": 331 + i, "count": 1,
         "args": [trav("preorder", 1 + i % 15, 1, 1000, 4000 + i, ["random", "skewed", "complete"][i % 3]),
                  trav("inorder", 1 + i % 15, 1, 1000, 4000 + i, ["random", "skewed", "complete"][i % 3])]}
        for i in range(240)],
 ref="""
    private int cursor;

    public TreeNode buildPreIn(int[] preorder, int[] inorder) {
        Map<Integer, Integer> where = new HashMap<>();       // value -> its place in the inorder walk
        for (int i = 0; i < inorder.length; i++) where.put(inorder[i], i);
        cursor = 0;
        return build(preorder, where, 0, inorder.length - 1);
    }

    /** The subtree whose inorder walk is the stretch lo..hi; preorder is consumed left to right. */
    private TreeNode build(int[] preorder, Map<Integer, Integer> where, int lo, int hi) {
        if (lo > hi) return null;
        int value = preorder[cursor++];
        TreeNode node = new TreeNode(value);
        int at = where.get(value);
        node.left = build(preorder, where, lo, at - 1);
        node.right = build(preorder, where, at + 1, hi);
        return node;
    }""",
 brute="""
    private int cursor;

    public TreeNode buildPreIn(int[] preorder, int[] inorder) {
        cursor = 0;
        return build(preorder, inorder, 0, inorder.length - 1);
    }

    private TreeNode build(int[] preorder, int[] inorder, int lo, int hi) {
        if (lo > hi) return null;
        int value = preorder[cursor++];
        int at = lo;
        while (inorder[at] != value) at++;                   // hunt for the root by hand, every single time
        TreeNode node = new TreeNode(value);
        node.left = build(preorder, inorder, lo, at - 1);
        node.right = build(preorder, inorder, at + 1, hi);
        return node;
    }""")

prob(slug="nodes-at-distance", stage=4, title="Everything k Steps Away", difficulty="Medium",
 whats="Add parent links so the tree becomes a graph, then walk out k steps from the target.",
 f=fn("distanceK", "List<Integer>", ("TreeNode", "root"), ("int", "target"), ("int", "k")),
 statement="""
A rumour starts at one desk in an office whose seating plan is a tree, and it passes only between a desk and the desks directly linked to it — including the one above. After exactly `k` passes, who has heard it?

All values are different and `target` is in the tree. Return the values of the nodes exactly `k` steps away from the target, in ascending order. If there are none, return an empty list.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the node values are all different", "target is a value in the tree",
                  "0 <= k <= 10^5"],
 hints=["Steps can go downwards but also upwards. What does a tree's wiring stop you doing?",
        "If a node knew its parent as well as its children, what kind of thing would the tree become?",
        "Once every step costs the same, what is the usual way to find everything exactly k steps out?"],
 trigger="“Distance k from a node, in any direction” → give nodes parent links and treat the tree as a graph.",
 examples=[([[20, 8, 30, 4, 12, None, 35], 8, 1], [4, 12, 20], "The desk above (20) and the two below (4 and 12), in ascending order."),
           ([[20, 8, 30, 4, 12, None, 35], 8, 2], [30], "Two steps from the 8 reaches only the 30, by way of the 20."),
           ([[20, 8, 30, 4, 12, None, 35], 20, 0], [20], "Nought steps is the target itself.")],
 tests=[[[1], 1, 0], [[1], 1, 5], [[2, 1], 1, 1], [[2, 1], 2, 1], [[5, 3, 8, 1, 4], 1, 3], [[7, None, 9, None, 11], 11, 2]],
 gen=[{"seed": 3501, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed", distinct=True), tval(0, 1), I(0, 30)]},
      {"seed": 3502, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "random", distinct=True), tval(0, 1), I(0, 20)]},
      {"seed": 3503, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete", distinct=True), tval(0, 1), I(0, 17)]},
      {"seed": 3504, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed", distinct=True), tval(0, 1), K(1)]}],
 cross=[{"seed": 341, "count": 90, "args": [treer(1, 15, 1, 100, "random", distinct=True), tval(0, 1), I(0, 5)]},
        {"seed": 342, "count": 60, "args": [treer(1, 10, 1, 100, "skewed", distinct=True), tval(0, 1), I(0, 4)]},
        {"seed": 343, "count": 50, "args": [treer(1, 15, 1, 100, "complete", distinct=True), tval(0, 1), I(0, 4)]},
        {"seed": 344, "count": 40, "args": [treer(1, 6, 1, 50, "random", distinct=True), tval(0, 1), I(0, 3)]}],
 ref="""
    public List<Integer> distanceK(TreeNode root, int target, int k) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode from = null;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {                           // one walk gives the parent links and the target
            TreeNode node = queue.poll();
            if (node.val == target) from = node;
            if (node.left != null) {
                parent.put(node.left, node);
                queue.add(node.left);
            }
            if (node.right != null) {
                parent.put(node.right, node);
                queue.add(node.right);
            }
        }
        List<Integer> out = new ArrayList<>();
        Set<TreeNode> seen = new HashSet<>();
        queue.clear();
        queue.add(from);
        seen.add(from);
        for (int step = 0; !queue.isEmpty(); step++) {
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                if (step == k) {
                    out.add(node.val);
                    continue;
                }
                for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)})
                    if (next != null && seen.add(next)) queue.add(next);
            }
            if (step == k) break;
        }
        Collections.sort(out);
        return out;
    }""",
 brute="""
    public List<Integer> distanceK(TreeNode root, int target, int k) {
        Map<TreeNode, TreeNode> parent = parents(root);
        TreeNode from = null;
        for (TreeNode node : allNodes(root)) if (node.val == target) from = node;
        Map<TreeNode, Integer> away = new HashMap<>();
        away.put(from, 0);
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(from);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)}) {
                if (next == null || away.containsKey(next)) continue;
                away.put(next, away.get(node) + 1);
                queue.add(next);
            }
        }
        List<Integer> out = new ArrayList<>();
        for (Map.Entry<TreeNode, Integer> e : away.entrySet()) if (e.getValue() == k) out.add(e.getKey().val);
        Collections.sort(out);
        return out;
    }
""" + SLOW_PARENTS)

prob(slug="infection-time", stage=4, title="How Long Until Everyone Knows", difficulty="Medium",
 whats="The same tree-as-graph trick: the answer is how many steps the furthest node is away.",
 f=fn("infectionTime", "int", ("TreeNode", "root"), ("int", "start")),
 statement="""
A notice is pinned up at one desk of the same tree-shaped office. Every minute, everyone who has read it tells the desks directly linked to theirs, above as well as below.

All values are different and `start` is in the tree. Return how many minutes pass before every desk has read the notice; if there is only the one desk, that is 0.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the node values are all different", "start is a value in the tree"],
 hints=["The previous rung found everything exactly k steps away. What is being asked for now?",
        "Which node decides the answer?",
        "If you walk outwards one minute at a time, what have you counted when nothing is left to visit?"],
 trigger="“Time for something to spread through a tree” → parent links, then the distance to the furthest node.",
 examples=[([[20, 8, 30, 4, 12, None, 35], 8], 3, "The 35 is furthest: 8 → 20 → 30 → 35."),
           ([[6], 6], 0, "Only one desk, which has already read it."),
           ([[2, 1], 1], 1, "")],
 tests=[[[1], 1], [[2, 1], 2], [[5, 3, 8], 3], [[5, 3, 8, 1], 8], [[7, None, 9, None, 11], 7], [[10, 5, 15, 1, 6, None, 20], 6]],
 gen=[{"seed": 3601, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed", distinct=True), tval(0, 1)]},
      {"seed": 3602, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "random", distinct=True), tval(0, 1)]},
      {"seed": 3603, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "complete", distinct=True), tval(0, 1)]},
      {"seed": 3604, "count": 1, "args": [tree(100000, -1000000000, 1000000000, "skewed", skewed="left", distinct=True), tval(0, 1)]}],
 cross=[{"seed": 351, "count": 90, "args": [treer(1, 15, 1, 100, "random", distinct=True), tval(0, 1)]},
        {"seed": 352, "count": 60, "args": [treer(1, 10, 1, 100, "skewed", distinct=True), tval(0, 1)]},
        {"seed": 353, "count": 50, "args": [treer(1, 15, 1, 100, "complete", distinct=True), tval(0, 1)]},
        {"seed": 354, "count": 40, "args": [treer(1, 6, 1, 50, "random", distinct=True), tval(0, 1)]}],
 ref="""
    public int infectionTime(TreeNode root, int start) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode from = null;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val == start) from = node;
            if (node.left != null) {
                parent.put(node.left, node);
                queue.add(node.left);
            }
            if (node.right != null) {
                parent.put(node.right, node);
                queue.add(node.right);
            }
        }
        Set<TreeNode> seen = new HashSet<>();
        queue.clear();
        queue.add(from);
        seen.add(from);
        int minutes = -1;
        while (!queue.isEmpty()) {                           // one round of the queue is one minute
            minutes++;
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)})
                    if (next != null && seen.add(next)) queue.add(next);
            }
        }
        return minutes;
    }""",
 brute="""
    public int infectionTime(TreeNode root, int start) {
        Map<TreeNode, TreeNode> parent = parents(root);
        TreeNode from = null;
        for (TreeNode node : allNodes(root)) if (node.val == start) from = node;
        Map<TreeNode, Integer> away = new HashMap<>();
        away.put(from, 0);
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(from);
        int furthest = 0;
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            furthest = Math.max(furthest, away.get(node));
            for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)}) {
                if (next == null || away.containsKey(next)) continue;
                away.put(next, away.get(node) + 1);
                queue.add(next);
            }
        }
        return furthest;
    }
""" + SLOW_PARENTS)


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "trees", "stage": p["stage"], "order": i, "title": p["title"],
                "difficulty": p["difficulty"], "whatsNew": p["whats"]}
        if p.get("out") is not None:
            p["f"]["outputArg"] = p["out"]
        meta["function"] = p["f"]
        meta["timeLimitMs"] = p.get("tl", 1000)
        meta["hints"] = p["hints"]
        meta["trigger"] = p["trigger"]
        if p.get("compare"): meta["compare"] = p["compare"]
        with open(os.path.join(d, "problem.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
        st = textwrap.dedent(p["statement"]).strip() + "\n\n**Constraints**\n" + "\n".join(f"- `{c}`" for c in p["constraints"]) + "\n"
        with open(os.path.join(d, "statement.md"), "w", encoding="utf-8") as f:
            f.write(st)
        for name, body in (("Solution.java", p["ref"]), ("Brute.java", p["brute"])):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write("import java.util.*;\n\nclass Solution {" + body.rstrip() + "\n}\n")
        tests = {"examples": [{"input": a, "output": o, **({"explanation": e} if e else {})} for a, o, e in p["examples"]],
                 "tests": [{"input": t} for t in p["tests"]],
                 "generated": p["gen"], "crosscheck": p["cross"]}
        with open(os.path.join(d, "tests.json"), "w", encoding="utf-8") as f:
            json.dump(tests, f, ensure_ascii=False, separators=(",", ":"))
    print(len(P), "problems written")

if __name__ == "__main__":
    main()
