"""Authoring source for the Linked List problem book.
Run:  python3 tools/book_linked_list.py   -> writes problems/linked-list/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs.
Most rungs here are about rewiring links with O(1) extra memory, so the natural brute (copy the values into an
ArrayList, solve there, rebuild the chain) is linear and is *allowed* to pass; only sort-list, merge-k-lists and
lru-cache have a brute that `JudgeCli judge <slug> submit` must reject.
Lists are JSON arrays: the harness turns them into ListNode chains and serialises a returned chain back to an array.
An empty chain comes back as `null`, which `ProblemStore` cannot accept as a written-out expected value, so the rungs
whose answer can be empty leave that case to a hidden test and let the reference supply the answer.
Two rungs add a `cycle` block, whose extra `pos` input the harness uses to close the chain into a loop without ever
passing it to the method.
One rung is a class-style ("design") problem: its single test argument is the list of calls to make.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "linked-list")
P = []

def prob(**k):
    P.append(k)

def fn(name, returns, *params):
    return {"name": name, "returns": returns, "params": [{"name": n, "type": t} for t, n in params]}

def design(class_name, ctor, methods):
    """methods: list of (name, returns, [(type, name), …])."""
    return {"className": class_name,
            "constructor": [{"name": n, "type": t} for t, n in ctor],
            "methods": [{"name": n, "returns": ret, "params": [{"name": pn, "type": pt} for pt, pn in ps]}
                        for n, ret, ps in methods]}

def arr(n, lo, hi, **opt):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi, **opt}

def arrr(nmin, nmax, lo, hi, **opt):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, **opt}

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def matrix(rows, cols, lo, hi):
    """rows chains of cols values each; with cols == 1 every chain is sorted by itself."""
    return {"kind": "intMatrix", "rows": rows, "cols": cols, "min": lo, "max": hi}

def grid(rows, cols, lo, hi):
    """rows chains of cols values, each chain ascending (sortedGrid also sorts the columns, which is harmless here)."""
    return {"kind": "sortedGrid", "rows": rows, "cols": cols, "min": lo, "max": hi}

def ops(count, ctor, methods, ctor_args=()):
    """methods: list of dicts with name/weight and optional args/needsSize/sizeDelta."""
    return {"kind": "ops", "count": count, "ctor": ctor, "ctorArgs": list(ctor_args), "methods": methods}

CYCLE = {"listArg": 0, "posArg": 1}

HOW_BUILT = """
**How the test is built:** the judge turns the array of values into a chain and then, unless `pos` is `-1`, makes the
last node point back at the node at index `pos`. Your method is given only the first node; `pos` is never passed to it.
"""

# Java fragments shared by several brutes / references.
BUILD = """
    /** A fresh chain holding these values, in this order. */
    private ListNode build(List<Integer> values) {
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int v : values) {
            tail.next = new ListNode(v);
            tail = tail.next;
        }
        return dummy.next;
    }"""

VALUES = """
    /** The values of the chain, from the front. */
    private List<Integer> values(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) out.add(c.val);
        return out;
    }"""

REVERSE = """
    /** Reverses a chain and returns its new first node. */
    private ListNode reverse(ListNode head) {
        ListNode prev = null, cur = head;
        while (cur != null) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }"""

# ============================== Stage 1: pointer basics ==============================
prob(slug="reverse-list", stage=0, title="Reverse a Chain", difficulty="Easy",
 whats="Three pointers (prev, cur, next): save next before you overwrite cur.next.",
 f=fn("reverseList", "ListNode", ("ListNode", "head")),
 statement="""
A podcast app keeps a listening queue as a chain: every episode holds a link to the one that plays after it. The user asks for the queue to play in the opposite order.

Return the first node of the reversed chain. Rewire the links rather than copying the values out — the whole job needs only a constant amount of extra memory.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["You want each node to point at the one in front of it instead. What is lost the instant you overwrite a node's link?",
        "Which nodes do you need to be holding at every step, and in which order do you update them?",
        "When the walk runs out of nodes, which of your variables is the new first node?"],
 trigger="“Reverse a chain of links” → walk it with prev, cur and next, turning one link per step.",
 examples=[([[1, 2, 3]], [3, 2, 1], "Each link is turned round, so the last episode becomes the first."),
           ([[7]], [7], "A single node is already reversed."),
           ([[1, 2]], [2, 1], "")],
 tests=[[[]], [[4, 4, 4]], [[0]], [[-5, 5]], [[1, 2, 3, 4, 5, 6]], [[1000000000, -1000000000]]],
 gen=[{"seed": 1101, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 1102, "count": 1, "args": [arr(100000, 7, 7)]},
      {"seed": 1103, "count": 1, "args": [arr(100000, -5, 5)]}],
 cross=[{"seed": 101, "count": 250, "args": [arrr(0, 10, -9, 9)]},
        {"seed": 102, "count": 150, "args": [arrr(0, 4, -2, 2)]}],
 ref="""
    public ListNode reverseList(ListNode head) {
        ListNode prev = null, cur = head;
        while (cur != null) {
            ListNode next = cur.next;               // save it: the very next line destroys this link
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }""",
 brute="""
    public ListNode reverseList(ListNode head) {
        List<Integer> values = values(head);        // copy everything out, reverse it there, build a new chain
        Collections.reverse(values);
        return build(values);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="merge-two-sorted", stage=0, title="Merge Two Sorted Chains", difficulty="Easy",
 whats="A dummy head removes the “which chain starts?” special case; attach the smaller front node each step (tie: take from a first).",
 f=fn("mergeTwo", "ListNode", ("ListNode", "a"), ("ListNode", "b")),
 statement="""
Two support queues are each already sorted by ticket priority, smallest first, and the team would rather work through a single queue.

Return the first node of one sorted chain holding every node of both. When the two front nodes have the same value, take the one from `a` first, so a node of `a` always comes before an equally urgent node of `b`.
""", constraints=["0 <= number of nodes in each chain <= 10^5", "-10^9 <= node value <= 10^9",
                  "a and b are each sorted in non-decreasing order"],
 hints=["The answer's first node is one of the two front nodes. How much special-case code does that cost you if you start from nothing?",
        "What if you start from a node that is thrown away at the end? What does the rest of the loop look like then?",
        "Once one chain runs out, how much work is left to do?"],
 trigger="“Merge two sorted chains” → a dummy head, then attach the smaller of the two fronts each step.",
 examples=[([[1, 3, 5], [2, 3, 6]], [1, 2, 3, 3, 5, 6], "Both 3s are equal, and the one from a is attached first."),
           ([[], [2, 4]], [2, 4], "One chain is empty, so the answer is the other one."),
           ([[1], [0]], [0, 1], "")],
 tests=[[[], []], [[1], []], [[], [1]], [[2, 2], [2, 2]], [[-1000000000], [1000000000]], [[1, 2, 3], [4, 5, 6]]],
 gen=[{"seed": 1201, "count": 2, "args": [arr(100000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000, sorted=True)]},
      {"seed": 1202, "count": 1, "args": [arr(100000, 1, 3, sorted=True), arr(100000, 1, 3, sorted=True)]},
      {"seed": 1203, "count": 1, "args": [arr(100000, -5, 5, sorted=True), arr(0, 0, 0)]}],
 cross=[{"seed": 111, "count": 250, "args": [arrr(0, 8, -9, 9, sorted=True), arrr(0, 8, -9, 9, sorted=True)]},
        {"seed": 112, "count": 150, "args": [arrr(0, 4, -2, 2, sorted=True), arrr(0, 4, -2, 2, sorted=True)]}],
 ref="""
    public ListNode mergeTwo(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy;     // a node to hang the answer off, thrown away at the end
        while (a != null && b != null) {
            if (a.val <= b.val) {                           // <= so an equal node of a goes first
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;                      // whatever is left is already sorted
        return dummy.next;
    }""",
 brute="""
    public ListNode mergeTwo(ListNode a, ListNode b) {
        List<Integer> values = new ArrayList<>();           // pour both chains into one list and sort it
        for (ListNode c = a; c != null; c = c.next) values.add(c.val);
        for (ListNode c = b; c != null; c = c.next) values.add(c.val);
        Collections.sort(values);
        return build(values);
    }
""" + BUILD)

prob(slug="remove-all-value", stage=0, title="Remove Every Matching Node", difficulty="Easy",
 whats="Dummy head again, so the first node can be deleted like any other.",
 f=fn("removeAll", "ListNode", ("ListNode", "head"), ("int", "val")),
 statement="""
A weather station writes its readings into a chain, one node per reading. One of its sensors is broken and always reports the same number, so every reading it produced has to go.

Return the first node of the chain with every node whose value is `val` removed. The surviving nodes keep their order.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9", "-10^9 <= val <= 10^9"],
 hints=["To unhook a node you have to change the link that points at it. Which node holds that link?",
        "The first node has nobody in front of it. What would make it stop being a special case?",
        "After unhooking a node, should you move on straight away, or look at the same place again?"],
 trigger="“Delete nodes anywhere, maybe the first one” → put a dummy head in front and delete from the node before.",
 examples=[([[1, 2, 6, 3, 6], 6], [1, 2, 3], "Both nodes holding 6 are unhooked."),
           ([[7, 7, 1], 7], [1], "The first two nodes go, so the answer starts further along."),
           ([[1, 2], 9], [1, 2], "Nothing matches.")],
 tests=[[[], 1], [[1], 1], [[1, 1], 1], [[1], 2], [[5, 5, 5, 5], 5], [[2, 1, 2, 1, 2], 2]],
 gen=[{"seed": 1301, "count": 2, "args": [arr(100000, 1, 3), I(1, 3)]},
      {"seed": 1302, "count": 1, "args": [arr(100000, 7, 7), K(7)]},
      {"seed": 1303, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(0)]}],
 cross=[{"seed": 121, "count": 250, "args": [arrr(0, 10, 1, 4), I(1, 4)]},
        {"seed": 122, "count": 150, "args": [arrr(0, 5, 1, 2), I(1, 2)]}],
 ref="""
    public ListNode removeAll(ListNode head, int val) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode prev = dummy;
        while (prev.next != null) {
            if (prev.next.val == val) prev.next = prev.next.next;   // unhook, and stay where you are
            else prev = prev.next;
        }
        return dummy.next;
    }""",
 brute="""
    public ListNode removeAll(ListNode head, int val) {
        List<Integer> kept = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) if (c.val != val) kept.add(c.val);
        return build(kept);
    }
""" + BUILD)

prob(slug="dedupe-sorted-list", stage=0, title="One Node per Value", difficulty="Easy",
 whats="Skip next while it has the same value as the current node.",
 f=fn("dedupeSorted", "ListNode", ("ListNode", "head")),
 statement="""
A till log is a chain of prices in non-decreasing order, and the same price twice in a row means the same item was scanned twice.

Return the chain with every run of equal values reduced to a single node, keeping the first node of each run.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the chain is sorted in non-decreasing order"],
 hints=["Because the chain is sorted, where are all the copies of a value?",
        "Standing on one node, how do you tell whether the node after it is a copy?",
        "After unhooking one copy, can you move on, or might there be another?"],
 trigger="“Collapse equal neighbours in a sorted chain” → from each node, skip next while it repeats the value.",
 examples=[([[1, 1, 2, 3, 3]], [1, 2, 3], "Each run shrinks to its first node."),
           ([[2, 2, 2]], [2], "One long run."),
           ([[1, 2]], [1, 2], "")],
 tests=[[[]], [[1]], [[1, 1]], [[1, 2]], [[0, 0, 0, 0, 0]], [[-3, -3, -1, 4, 4, 4, 9]]],
 gen=[{"seed": 1401, "count": 2, "args": [arr(100000, 1, 10, sorted=True)]},
      {"seed": 1402, "count": 1, "args": [arr(100000, 5, 5)]},
      {"seed": 1403, "count": 1, "args": [arr(100000, -1000000000, 1000000000, sorted=True)]}],
 cross=[{"seed": 131, "count": 250, "args": [arrr(0, 10, 1, 4, sorted=True)]},
        {"seed": 132, "count": 150, "args": [arrr(0, 6, 1, 2, sorted=True)]}],
 ref="""
    public ListNode dedupeSorted(ListNode head) {
        ListNode cur = head;
        while (cur != null) {
            while (cur.next != null && cur.next.val == cur.val) cur.next = cur.next.next;   // skip the copies
            cur = cur.next;
        }
        return head;
    }""",
 brute="""
    public ListNode dedupeSorted(ListNode head) {
        List<Integer> kept = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next)
            if (kept.isEmpty() || kept.get(kept.size() - 1) != c.val) kept.add(c.val);
        return build(kept);
    }
""" + BUILD)

prob(slug="middle-node", stage=0, title="Jump to the Middle", difficulty="Easy",
 whats="Slow moves 1, fast moves 2; when fast stops, slow is the middle (the SECOND middle for even lengths).",
 f=fn("middle", "ListNode", ("ListNode", "head")),
 statement="""
A long audio book is stored as a chain of chapters, and the player offers a "jump to the middle" button.

Return the middle node, which is the chain read from the middle onwards. When the chain has an even number of nodes there are two middles; return the second of them. You do not know the length in advance, and one pass is enough.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Counting the nodes first and then walking half of them works. What does it cost you?",
        "If one walker takes two steps for every one step of another, where is the slow one when the fast one runs out?",
        "What exactly should stop the fast walker, so that an even length lands on the second middle?"],
 trigger="“Find the middle in one pass” → a slow pointer and a fast pointer moving two steps at a time.",
 examples=[([[1, 2, 3, 4, 5]], [3, 4, 5], "The 3 has two nodes on each side."),
           ([[1, 2, 3, 4]], [3, 4], "An even length has two middles, and the second one wins."),
           ([[9]], [9], "")],
 tests=[[[1]], [[1, 2]], [[1, 2, 3]], [[4, 4, 4, 4]], [[1, 2, 3, 4, 5, 6]], [[-1000000000, 0, 1000000000]]],
 gen=[{"seed": 1501, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 1502, "count": 1, "args": [arr(99999, 1, 9)]},
      {"seed": 1503, "count": 1, "args": [arr(100000, 3, 3)]}],
 cross=[{"seed": 141, "count": 250, "args": [arrr(1, 10, -9, 9)]},
        {"seed": 142, "count": 150, "args": [arrr(1, 4, -2, 2)]}],
 ref="""
    public ListNode middle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {      // fast covers twice the ground
            slow = slow.next;
            fast = fast.next.next;
        }
        return slow;
    }""",
 brute="""
    public ListNode middle(ListNode head) {
        int n = 0;                                       // count first, then walk half of it: two passes
        for (ListNode c = head; c != null; c = c.next) n++;
        ListNode cur = head;
        for (int i = 0; i < n / 2; i++) cur = cur.next;
        return cur;
    }""")

prob(slug="has-cycle", stage=0, title="Does the Chain Loop?", difficulty="Easy",
 whats="Floyd: slow and fast meet if and only if there is a cycle, using O(1) memory.",
 f=fn("hasCycle", "boolean", ("ListNode", "head")), cycle=CYCLE,
 statement="""
A build system stores the steps of a pipeline as a chain, each step pointing at the step that follows it. A careless edit can make a step point back at an earlier one, and then any tool that just follows the links runs for ever.

Return `true` if following the links from `head` never ends, and `false` if it reaches a node with no next. Remembering every node you have visited answers this, but costs memory proportional to the chain; aim for a constant amount instead.
""" + HOW_BUILT, constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                              "-1 <= pos <= number of nodes - 1"],
 hints=["Two walkers set off together, one twice as fast as the other. On a straight chain, what happens to them?",
        "On a chain that loops, both walkers end up going round for ever. Does the gap between them stay the same?",
        "If the gap changes by one every step and the track has a fixed length, can they miss each other for ever?"],
 trigger="“Does following the links go round for ever?” → a slow and a fast pointer; they meet exactly when there is a loop.",
 examples=[([[3, 2, 0, 4], 1], True, "The last node points back at the node holding 2, so the walk never ends."),
           ([[1, 2], -1], False, "The chain simply ends."),
           ([[8], 0], True, "The single node points at itself.")],
 tests=[[[], -1], [[1], -1], [[1, 2], 0], [[1, 2], 1], [[5, 5, 5], 0], [[1, 2, 3, 4, 5], 2]],
 gen=[{"seed": 1601, "count": 1, "args": [arr(100000, -1000000000, 1000000000), I(0, 99999)]},
      {"seed": 1602, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(-1)]},
      {"seed": 1603, "count": 1, "args": [arr(100000, 1, 9), K(0)]},
      {"seed": 1604, "count": 1, "args": [arr(100000, 1, 9), K(99999)]}],
 cross=[{"seed": 151, "count": 150, "args": [arr(8, -9, 9), I(-1, 7)]},
        {"seed": 152, "count": 100, "args": [arr(3, -3, 3), I(-1, 2)]},
        {"seed": 153, "count": 60, "args": [arr(1, 0, 1), I(-1, 0)]}],
 ref="""
    public boolean hasCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;          // the gap shrinks by one a step, so on a loop they must collide
        }
        return false;                               // fast ran off the end: the chain is straight
    }""",
 brute="""
    public boolean hasCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();       // remember every node, which costs memory for the whole chain
        for (ListNode c = head; c != null; c = c.next) if (!seen.add(c)) return true;
        return false;
    }""")

# ============================== Stage 2: pointer tricks ==============================
prob(slug="remove-nth-from-end", stage=1, title="Remove the n-th From the End", difficulty="Medium",
 whats="Move fast n steps ahead, then move both: when fast reaches the end, slow is just before the node to delete.",
 f=fn("removeNthFromEnd", "ListNode", ("ListNode", "head"), ("int", "n")),
 statement="""
A download manager lists finished files as a chain, the newest at the end, and the user clears the `n`-th entry counting back from the end.

Positions from the end are counted from 1, so `n = 1` is the last node. Return the first node of the chain with that node removed, in a single pass.
""", constraints=["1 <= number of nodes <= 10^5", "1 <= n <= number of nodes", "-10^9 <= node value <= 10^9"],
 hints=["You cannot walk backwards. What do you know about the node to delete once you have reached the end?",
        "Suppose two walkers are exactly n nodes apart. When the front one falls off the end, where is the other?",
        "You have to change the link of the node *before* the victim. How does that shift the gap you want?"],
 trigger="“The n-th node from the end” → two pointers n apart, moved together until the front one runs out.",
 examples=[([[1, 2, 3, 4, 5], 2], [1, 2, 3, 5], "The second node from the end is the 4."),
           ([[1, 2], 1], [1], "The last node goes."),
           ([[1, 2, 3], 3], [2, 3], "n equals the length, so the first node goes.")],
 tests=[[[1], 1], [[1, 2], 2], [[7, 7, 7], 2], [[1, 2, 3, 4], 4], [[1, 2, 3, 4], 1], [[-5, 0, 5], 2]],
 gen=[{"seed": 1701, "count": 2, "args": [arr(100000, -1000000000, 1000000000), I(1, 100000)]},
      {"seed": 1702, "count": 1, "args": [arr(100000, 1, 9), K(1)]},
      {"seed": 1703, "count": 1, "args": [arr(100000, 1, 9), K(100000)]}],
 cross=[{"seed": 161, "count": 150, "args": [arr(6, -9, 9), I(1, 6)]},
        {"seed": 162, "count": 100, "args": [arr(2, -3, 3), I(1, 2)]},
        {"seed": 163, "count": 60, "args": [arr(1, 0, 1), K(1)]}],
 ref="""
    public ListNode removeNthFromEnd(ListNode head, int n) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode fast = head, slow = dummy;         // slow starts one node earlier, so it lands *before* the victim
        for (int i = 0; i < n; i++) fast = fast.next;
        while (fast != null) {
            fast = fast.next;
            slow = slow.next;
        }
        slow.next = slow.next.next;
        return dummy.next;
    }""",
 brute="""
    public ListNode removeNthFromEnd(ListNode head, int n) {
        List<Integer> values = values(head);        // copy out, delete by index, rebuild
        values.remove(values.size() - n);
        return build(values);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="delete-middle", stage=1, title="Delete the Middle Node", difficulty="Medium",
 whats="Middle-finding with one step of delay, so slow stops BEFORE the middle (second middle for even lengths).",
 f=fn("deleteMiddle", "ListNode", ("ListNode", "head")),
 statement="""
A delivery route is stored as a chain of stops, and the stop in the middle has closed, so the van has to drive straight past it.

Return the first node of the chain with its middle node removed. With an odd number of stops that is the node with equally many on each side; with an even number there are two middles and the second one goes. A chain of a single node becomes empty.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["The previous rungs can find the middle. What else do you need in hand before you can unhook it?",
        "If the slow walker set off one node later, or the fast one one node earlier, where would slow stop?",
        "What should happen when the chain has just one node?"],
 trigger="“Delete the middle in one pass” → run the slow/fast walk one step behind, so slow stops before the middle.",
 examples=[([[1, 2, 3, 4, 5]], [1, 2, 4, 5], "The 3 is the middle."),
           ([[1, 2, 3, 4]], [1, 2, 4], "An even length has two middles, and the second one, the 3, goes."),
           ([[1, 2]], [1], "Two nodes, so the second of them is the middle.")],
 tests=[[[1]], [[1, 2]], [[1, 2, 3]], [[6, 6, 6, 6]], [[1, 2, 3, 4, 5, 6]], [[-1, 0, 1, 2]]],
 gen=[{"seed": 1801, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 1802, "count": 1, "args": [arr(99999, 1, 9)]},
      {"seed": 1803, "count": 1, "args": [arr(100000, 4, 4)]}],
 cross=[{"seed": 171, "count": 250, "args": [arrr(1, 10, -9, 9)]},
        {"seed": 172, "count": 150, "args": [arrr(1, 4, -2, 2)]}],
 ref="""
    public ListNode deleteMiddle(ListNode head) {
        if (head.next == null) return null;             // one node, and it is the middle
        ListNode before = head, fast = head.next.next;  // fast starts two nodes along: that is the step of delay
        while (fast != null && fast.next != null) {
            before = before.next;
            fast = fast.next.next;
        }
        before.next = before.next.next;
        return head;
    }""",
 brute="""
    public ListNode deleteMiddle(ListNode head) {
        List<Integer> values = values(head);
        values.remove(values.size() / 2);               // the second middle when the length is even
        return build(values);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="cycle-entry", stage=1, title="Where the Loop Closes", difficulty="Medium",
 whats="After slow and fast meet, restart one pointer at the head; moving both one step at a time, they meet at the entry.",
 f=fn("cycleEntryValue", "int", ("ListNode", "head")), cycle=CYCLE,
 statement="""
A spreadsheet's formulas form a chain of cells, each one reading the cell after it. If the chain loops, recalculation never finishes, and the user wants to be shown the cell where the loop closes — the first cell that is visited twice.

All the values in the chain are different and all of them are positive. Return the value of the node the last link points back at, or `-1` if the chain simply ends. A constant amount of extra memory is enough.
""" + HOW_BUILT, constraints=["0 <= number of nodes <= 10^5", "1 <= node value <= 10^9",
                              "the node values are all different", "-1 <= pos <= number of nodes - 1"],
 hints=["Start as in the previous cycle rung. Once the two walkers collide, what do you actually know about where they are?",
        "Call the distance from the head to the entry d. Write down how far each walker has travelled when they meet, and compare.",
        "The two distances differ by whole laps of the loop. What does that say about a walker starting again from the head?"],
 trigger="“Which node does the loop start at?” → let slow and fast meet, then walk one pointer from the head in step with one from the meeting point.",
 examples=[([[3, 2, 0, 4], 1], 2, "The last node points back at the node holding 2, so that is where the loop closes."),
           ([[1, 2], -1], -1, "No loop, and values are positive, so -1 cannot be mistaken for a node."),
           ([[8], 0], 8, "The single node points at itself.")],
 tests=[[[], -1], [[7], -1], [[1, 2], 0], [[1, 2], 1], [[1, 2, 3, 4, 5], 2], [[1, 2, 3, 4, 5], 4]],
 gen=[{"seed": 1901, "count": 1, "args": [arr(100000, 1, 1000000000, distinct=True), I(0, 99999)]},
      {"seed": 1902, "count": 1, "args": [arr(100000, 1, 1000000000, distinct=True), K(-1)]},
      {"seed": 1903, "count": 1, "args": [arr(100000, 1, 1000000000, distinct=True), K(0)]},
      {"seed": 1904, "count": 1, "args": [arr(100000, 1, 1000000000, distinct=True), K(50000)]}],
 cross=[{"seed": 181, "count": 150, "args": [arr(8, 1, 100, distinct=True), I(-1, 7)]},
        {"seed": 182, "count": 100, "args": [arr(3, 1, 50, distinct=True), I(-1, 2)]},
        {"seed": 183, "count": 60, "args": [arr(1, 1, 9), I(-1, 0)]}],
 ref="""
    public int cycleEntryValue(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {
                // fast has walked exactly one whole number of laps more than slow, so the distance from the
                // meeting point to the entry is the same as the distance from the head to the entry
                ListNode fromHead = head;
                while (fromHead != slow) {
                    fromHead = fromHead.next;
                    slow = slow.next;
                }
                return fromHead.val;
            }
        }
        return -1;
    }""",
 brute="""
    public int cycleEntryValue(ListNode head) {
        Set<ListNode> seen = new HashSet<>();       // the first node seen twice is where the loop closes
        for (ListNode c = head; c != null; c = c.next) if (!seen.add(c)) return c.val;
        return -1;
    }""")

prob(slug="palindrome-list", stage=1, title="Does the Chain Read Both Ways?", difficulty="Easy",
 whats="O(1) memory: find the middle, reverse the second half, compare (restoring the chain afterwards is optional).",
 f=fn("isPalindromeList", "boolean", ("ListNode", "head")),
 statement="""
A gene-matching tool stores a strand as a chain of codes and needs to know whether the strand reads the same in both directions.

Return `true` if the values read the same forwards and backwards. An empty chain counts as reading the same both ways. Copying the values into an array makes this easy; try instead to do it with a constant amount of extra memory, rewiring part of the chain as you go.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["You can walk forwards only. What would have to be true of the chain for the comparison to be easy?",
        "Which two rungs you have already done would give you a chain that *can* be walked from the far end?",
        "Where should the reversal start, so that an odd length leaves the middle node out of the comparison?"],
 trigger="“Compare a chain with itself backwards in O(1) memory” → find the middle, reverse the second half, walk both.",
 examples=[([[1, 2, 2, 1]], True, "The two halves mirror each other."),
           ([[1, 2, 3, 2, 1]], True, "An odd length leaves the middle node unpaired, which is fine."),
           ([[1, 2]], False, "")],
 tests=[[[]], [[1]], [[1, 1]], [[1, 2, 1]], [[4, 4, 4, 4, 4]], [[1, 2, 3, 3, 2, 2]]],
 gen=[{"seed": 2001, "count": 2, "args": [arr(100000, 0, 0)]},
      {"seed": 2002, "count": 1, "args": [arr(100000, 1, 2)]},
      {"seed": 2003, "count": 1, "args": [arr(99999, -1000000000, 1000000000)]}],
 cross=[{"seed": 191, "count": 250, "args": [arrr(0, 10, 1, 2)]},
        {"seed": 192, "count": 150, "args": [arrr(0, 6, 1, 3)]}],
 ref="""
    public boolean isPalindromeList(ListNode head) {
        if (head == null || head.next == null) return true;
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {    // slow stops at the end of the first half
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = reverse(slow.next);
        boolean same = true;
        ListNode a = head, b = second;
        while (same && b != null) {                              // the second half is never the longer one
            if (a.val != b.val) same = false;
            a = a.next;
            b = b.next;
        }
        slow.next = reverse(second);                             // leave the chain as it was found
        return same;
    }
""" + REVERSE,
 brute="""
    public boolean isPalindromeList(ListNode head) {
        List<Integer> values = new ArrayList<>();                // copy it all out and walk from both ends
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        for (int i = 0, j = values.size() - 1; i < j; i++, j--)
            if (!values.get(i).equals(values.get(j))) return false;
        return true;
    }""")

prob(slug="odd-even-list", stage=1, title="Split the Shuffle Apart", difficulty="Medium",
 whats="Build two chains (odd positions, even positions, 1-based) in one pass and join them.",
 f=fn("oddEven", "ListNode", ("ListNode", "head")),
 statement="""
A dealer built one chain by alternating two piles, taking a card from the first pile, then one from the second, and so on. Undo it.

Counting positions from 1, return the chain rearranged so that every node in an odd position comes first, in their original order, followed by every node in an even position, also in their original order. Move the nodes by rewiring links, using a constant amount of extra memory; the values stay in the nodes that hold them.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Two chains have to come out of one. What do you need to remember about each of them while you walk?",
        "Standing on a node of the odd chain, where is the next node of the odd chain?",
        "Which end of which chain do you have to have kept, so the two can be joined when the walk is over?"],
 trigger="“Separate a chain by position” → grow two chains at once, then link the tail of one to the head of the other.",
 examples=[([[1, 2, 3, 4, 5]], [1, 3, 5, 2, 4], "Positions 1, 3 and 5 come first, then positions 2 and 4."),
           ([[10, 20, 30, 40]], [10, 30, 20, 40], ""),
           ([[1, 2]], [1, 2], "Nothing moves when there is one node in each pile.")],
 tests=[[[]], [[1]], [[1, 2]], [[1, 2, 3]], [[5, 5, 5, 5, 5]], [[1, 2, 3, 4, 5, 6, 7]]],
 gen=[{"seed": 2101, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 2102, "count": 1, "args": [arr(99999, 1, 9)]},
      {"seed": 2103, "count": 1, "args": [arr(100000, 2, 2)]}],
 cross=[{"seed": 201, "count": 250, "args": [arrr(0, 10, -9, 9)]},
        {"seed": 202, "count": 150, "args": [arrr(0, 5, -2, 2)]}],
 ref="""
    public ListNode oddEven(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode odd = head, even = head.next, evenHead = even;     // keep the start of the even chain for the join
        while (even != null && even.next != null) {
            odd.next = even.next;
            odd = odd.next;
            even.next = odd.next;
            even = even.next;
        }
        odd.next = evenHead;
        return head;
    }""",
 brute="""
    public ListNode oddEven(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < values.size(); i += 2) out.add(values.get(i));
        for (int i = 1; i < values.size(); i += 2) out.add(values.get(i));
        return build(out);
    }
""" + BUILD)

# ============================== Stage 3: rewiring ==============================
prob(slug="reverse-between", stage=2, title="Reverse a Stretch", difficulty="Medium",
 whats="Remember the node before position left (1-based), reverse the section, reconnect both ends.",
 f=fn("reverseBetween", "ListNode", ("ListNode", "head"), ("int", "left"), ("int", "right")),
 statement="""
A playlist is stored as a chain, and the user selects a stretch of it and asks for just that stretch to play backwards.

Positions are counted from 1. Return the first node of the chain with the nodes from position `left` to position `right` in reverse order and everything outside that stretch untouched.
""", constraints=["1 <= number of nodes <= 10^5", "1 <= left <= right <= number of nodes",
                  "-10^9 <= node value <= 10^9"],
 hints=["Reversing the stretch itself is the first rung again. What breaks around it?",
        "Which two nodes end up with the wrong links once the stretch has been turned round, and what should each point at?",
        "What if the stretch starts at the very first node? Which trick from stage 1 removes that special case?"],
 trigger="“Reverse only part of a chain” → hold the node before the stretch, reverse inside it, then sew both seams.",
 examples=[([[1, 2, 3, 4, 5], 2, 4], [1, 4, 3, 2, 5], "Only the middle three nodes turn round."),
           ([[1, 2, 3], 1, 3], [3, 2, 1], "The stretch is the whole chain."),
           ([[7, 8], 2, 2], [7, 8], "A stretch of one node changes nothing.")],
 tests=[[[1], 1, 1], [[1, 2], 1, 2], [[1, 2], 2, 2], [[1, 2, 3, 4], 1, 2], [[5, 5, 5], 1, 3], [[1, 2, 3, 4, 5], 3, 5]],
 gen=[{"seed": 2201, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(1), K(100000)]},
      {"seed": 2202, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(2), K(99999)]},
      {"seed": 2203, "count": 1, "args": [arr(100000, 1, 9), K(50000), K(50000)]},
      {"seed": 2204, "count": 1, "args": [arr(100000, 1, 9), K(1), K(50000)]}],
 cross=[{"seed": 211, "count": 60, "args": [arr(6, -9, 9), K(1), I(1, 6)]},
        {"seed": 212, "count": 50, "args": [arr(6, -9, 9), K(2), I(2, 6)]},
        {"seed": 213, "count": 40, "args": [arr(6, -9, 9), K(3), I(3, 6)]},
        {"seed": 214, "count": 30, "args": [arr(6, -9, 9), K(5), I(5, 6)]},
        {"seed": 215, "count": 50, "args": [arr(2, -3, 3), K(1), I(1, 2)]},
        {"seed": 216, "count": 30, "args": [arr(1, 0, 1), K(1), K(1)]}],
 ref="""
    public ListNode reverseBetween(ListNode head, int left, int right) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode before = dummy;
        for (int i = 1; i < left; i++) before = before.next;        // the node just in front of the stretch
        ListNode prev = null, cur = before.next;
        for (int i = left; i <= right; i++) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        before.next.next = cur;                                     // old first node of the stretch is now its last
        before.next = prev;                                         // and prev is the stretch's new first node
        return dummy.next;
    }""",
 brute="""
    public ListNode reverseBetween(ListNode head, int left, int right) {
        List<Integer> values = values(head);
        Collections.reverse(values.subList(left - 1, right));       // reverse the slice in the copy
        return build(values);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="swap-pairs", stage=2, title="Swap Every Two Neighbours", difficulty="Medium",
 whats="Rewire nodes (don't swap values) two at a time from a dummy head.",
 f=fn("swapPairs", "ListNode", ("ListNode", "head")),
 statement="""
A seating chart is stored as a chain, and every pair of neighbours agrees to trade places.

Return the first node of the chain with each pair of adjacent nodes swapped: the first with the second, the third with the fourth, and so on. If the chain has an odd number of nodes the last one stays where it is. Do the swap by rewiring links rather than by exchanging the values between nodes.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Three links change for every pair. Which three, and what should each of them point at afterwards?",
        "The first pair has no node in front of it. What removes that special case?",
        "After a pair has been swapped, which node is now the one that the next pair hangs off?"],
 trigger="“Swap neighbours in a chain, nodes not values” → a dummy head and three link changes per pair.",
 examples=[([[1, 2, 3, 4]], [2, 1, 4, 3], "Each pair trades places."),
           ([[1, 2, 3]], [2, 1, 3], "An odd length leaves the last node alone."),
           ([[1]], [1], "")],
 tests=[[[]], [[1]], [[1, 2]], [[3, 3, 3, 3]], [[1, 2, 3, 4, 5]], [[-1, 1, -2, 2, -3, 3]]],
 gen=[{"seed": 2301, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 2302, "count": 1, "args": [arr(99999, 1, 9)]},
      {"seed": 2303, "count": 1, "args": [arr(100000, 6, 6)]}],
 cross=[{"seed": 221, "count": 250, "args": [arrr(0, 10, -9, 9)]},
        {"seed": 222, "count": 150, "args": [arrr(0, 5, -2, 2)]}],
 ref="""
    public ListNode swapPairs(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode before = dummy;
        while (before.next != null && before.next.next != null) {
            ListNode first = before.next, second = first.next;
            first.next = second.next;           // three links: round the pair, and the one pointing into it
            second.next = first;
            before.next = second;
            before = first;                     // first is now the back of the swapped pair
        }
        return dummy.next;
    }""",
 brute="""
    public ListNode swapPairs(ListNode head) {
        List<Integer> values = values(head);
        for (int i = 0; i + 1 < values.size(); i += 2) Collections.swap(values, i, i + 1);
        return build(values);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="rotate-list", stage=2, title="Rotate the Rota", difficulty="Medium",
 whats="Close the chain into a ring, then cut it n − (k % n) steps from the head.",
 f=fn("rotateRight", "ListNode", ("ListNode", "head"), ("int", "k")),
 statement="""
A rota of on-call engineers is stored as a chain, and the manager pushes everybody back by `k` places: the last `k` names move to the front, keeping their order among themselves.

Return the first node of the rotated chain. `k` may be far larger than the chain, in which case the rota simply goes round more than once.
""", constraints=["0 <= number of nodes <= 10^5", "0 <= k <= 2 * 10^9", "-10^9 <= node value <= 10^9"],
 hints=["Rotating by the length changes nothing. What does that say about huge values of k?",
        "The answer's first node is somewhere in the middle of the chain. Counting from the front, which one is it?",
        "If the last node pointed at the first one, how many links would you have to change to finish the job?"],
 trigger="“Rotate a chain by k” → reduce k by the length, close the chain into a ring, cut it in the right place.",
 examples=[([[1, 2, 3, 4, 5], 2], [4, 5, 1, 2, 3], "The last two names move to the front."),
           ([[1, 2], 5], [2, 1], "Five turns of a two-name rota is the same as one."),
           ([[1, 2, 3], 3], [1, 2, 3], "A whole number of turns changes nothing.")],
 tests=[[[], 3], [[1], 1000000000], [[1, 2], 0], [[1, 2], 1], [[4, 4, 4], 2], [[1, 2, 3, 4, 5], 2000000000]],
 gen=[{"seed": 2401, "count": 2, "args": [arr(100000, -1000000000, 1000000000), I(0, 2000000000)]},
      {"seed": 2402, "count": 1, "args": [arr(100000, 1, 9), K(100000)]},
      {"seed": 2403, "count": 1, "args": [arr(100000, 1, 9), K(1)]}],
 cross=[{"seed": 231, "count": 250, "args": [arrr(0, 10, -9, 9), I(0, 25)]},
        {"seed": 232, "count": 150, "args": [arrr(0, 5, -2, 2), I(0, 2000000000)]}],
 ref="""
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;
        int n = 1;
        ListNode tail = head;
        while (tail.next != null) {
            tail = tail.next;
            n++;
        }
        int turns = k % n;
        if (turns == 0) return head;
        tail.next = head;                               // close it into a ring
        ListNode newTail = head;
        for (int i = 1; i < n - turns; i++) newTail = newTail.next;
        ListNode newHead = newTail.next;
        newTail.next = null;                            // and cut the ring open again
        return newHead;
    }""",
 brute="""
    public ListNode rotateRight(ListNode head, int k) {
        List<Integer> values = values(head);
        if (values.isEmpty()) return null;
        int turns = k % values.size();
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < values.size(); i++) out.add(values.get((i - turns + values.size()) % values.size()));
        return build(out);
    }
""" + VALUES + "\n" + BUILD)

prob(slug="partition-list", stage=2, title="Light Parcels First", difficulty="Medium",
 whats="Two dummy chains, values < x and values >= x, keep relative order, then join.",
 f=fn("partition", "ListNode", ("ListNode", "head"), ("int", "x")),
 statement="""
A queue of parcels is stored as a chain, and the depot wants every parcel lighter than `x` handled before all the others, without otherwise disturbing the queue.

Return the first node of the chain rearranged so that every node with a value less than `x` comes before every node with a value of `x` or more. Inside each of the two groups the original order must be kept.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9", "-10^9 <= x <= 10^9"],
 hints=["Each node belongs to one of two groups. What if you simply grew both groups as you walked?",
        "Order has to be kept inside each group. Which end of each group do you therefore add to?",
        "What is left to do once the walk is over, and which group's end do you need for it?"],
 trigger="“Split a chain in two by a test, keeping order” → two chains with dummy heads, joined at the end.",
 examples=[([[1, 4, 3, 2, 5, 2], 3], [1, 2, 2, 4, 3, 5], "The light parcels keep the order 1, 2, 2 and the heavy ones 4, 3, 5."),
           ([[2, 1], 2], [1, 2], ""),
           ([[1, 2], 5], [1, 2], "Everything is light, so nothing moves.")],
 tests=[[[], 1], [[1], 1], [[1], 2], [[3, 3, 3], 3], [[5, 1, 5, 1], 3], [[-1000000000, 1000000000], 0]],
 gen=[{"seed": 2501, "count": 2, "args": [arr(100000, 1, 10), I(1, 10)]},
      {"seed": 2502, "count": 1, "args": [arr(100000, 5, 5), K(5)]},
      {"seed": 2503, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(0)]}],
 cross=[{"seed": 241, "count": 250, "args": [arrr(0, 10, 1, 6), I(1, 6)]},
        {"seed": 242, "count": 150, "args": [arrr(0, 5, 1, 3), I(1, 3)]}],
 ref="""
    public ListNode partition(ListNode head, int x) {
        ListNode lightHead = new ListNode(0), heavyHead = new ListNode(0);
        ListNode light = lightHead, heavy = heavyHead;
        for (ListNode c = head; c != null; c = c.next) {
            if (c.val < x) {
                light.next = c;
                light = c;
            } else {
                heavy.next = c;
                heavy = c;
            }
        }
        heavy.next = null;                      // the last heavy node may still point back into the light group
        light.next = heavyHead.next;
        return lightHead.next;
    }""",
 brute="""
    public ListNode partition(ListNode head, int x) {
        List<Integer> out = new ArrayList<>(), heavy = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) {
            if (c.val < x) out.add(c.val);
            else heavy.add(c.val);
        }
        out.addAll(heavy);
        return build(out);
    }
""" + BUILD)

prob(slug="reorder-list", stage=2, title="Alternate From Both Ends", difficulty="Medium",
 whats="Three skills combined: middle, reverse the second half, merge alternately (L0 → Ln → L1 → Ln−1 …).",
 f=fn("reorder", "void", ("ListNode", "head")), out=0,
 statement="""
A conference programme is stored as a chain of talks, and the organisers want to alternate between the start and the end of the list: the first talk, then the last, then the second, then the second to last, and so on until every talk has been placed.

Rearrange the chain **in place** so that it reads in that order. Your method returns nothing; the chain hanging off `head` is the answer. Rewire the links with a constant amount of extra memory.
""", constraints=["1 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Which three things that earlier rungs taught you would make this easy if you had them?",
        "Walking from the end is impossible, but you have already turned a half of a chain round once before.",
        "When the two halves are woven together, how do you make sure the chain ends instead of looping back?"],
 trigger="“First, last, second, second to last …” → split at the middle, reverse the back half, weave the two together.",
 examples=[([[1, 2, 3, 4]], [1, 4, 2, 3], "First, last, second, second to last."),
           ([[1, 2, 3, 4, 5]], [1, 5, 2, 4, 3], "An odd length leaves the middle talk at the end."),
           ([[1, 2, 3]], [1, 3, 2], "")],
 tests=[[[1]], [[1, 2]], [[5, 5, 5, 5]], [[1, 2, 3, 4, 5, 6]], [[1, 2, 3, 4, 5, 6, 7]], [[-1000000000, 0, 1000000000]]],
 gen=[{"seed": 2601, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 2602, "count": 1, "args": [arr(99999, 1, 9)]},
      {"seed": 2603, "count": 1, "args": [arr(100000, 8, 8)]}],
 cross=[{"seed": 251, "count": 250, "args": [arrr(1, 10, -9, 9)]},
        {"seed": 252, "count": 150, "args": [arrr(1, 5, -2, 2)]}],
 ref="""
    public void reorder(ListNode head) {
        if (head == null || head.next == null) return;
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {       // slow ends at the back of the first half
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = reverse(slow.next);
        slow.next = null;                                           // cut the chain in two
        ListNode a = head, b = second;
        while (b != null) {                                         // weave the reversed back half into the front
            ListNode nextA = a.next, nextB = b.next;
            a.next = b;
            b.next = nextA;
            a = nextA;
            b = nextB;
        }
    }
""" + REVERSE,
 brute="""
    public void reorder(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        List<Integer> woven = new ArrayList<>();
        for (int lo = 0, hi = values.size() - 1; lo <= hi; lo++, hi--) {
            woven.add(values.get(lo));
            if (lo != hi) woven.add(values.get(hi));
        }
        ListNode cur = head;                                        // write the values back into the same nodes
        for (int v : woven) {
            cur.val = v;
            cur = cur.next;
        }
    }""")

prob(slug="remove-all-repeats", stage=2, title="Keep Only the Unique", difficulty="Medium",
 whats="Sorted chain: delete EVERY value that appears more than once, using a dummy head and run skipping.",
 f=fn("removeAllRepeats", "ListNode", ("ListNode", "head")),
 statement="""
A library catalogue is a chain of shelf numbers in non-decreasing order. A number that appears more than once means a duplicated record, and none of those copies can be trusted, so all of them have to go.

Return the chain holding only the nodes whose value appears exactly once.
""", constraints=["0 <= number of nodes <= 10^5", "-10^9 <= node value <= 10^9",
                  "the chain is sorted in non-decreasing order"],
 hints=["An earlier rung kept the first node of each run. What has to change if the whole run must go instead?",
        "Standing in front of a run, how do you find out whether it has more than one node before deciding?",
        "Where does the node in front of a deleted run have to end up pointing?"],
 trigger="“Delete every repeated value, not just the copies” → a dummy head, and skip whole runs at once.",
 examples=[([[1, 2, 3, 3, 4, 4, 5]], [1, 2, 5], "The runs of 3s and 4s go completely."),
           ([[1, 1, 1, 2, 3]], [2, 3], "The run of 1s is at the front, so the answer starts later."),
           ([[1, 2]], [1, 2], "Nothing repeats here, so the whole chain survives.")],
 tests=[[[]], [[1]], [[1, 1]], [[1, 2]], [[2, 2, 2, 2]], [[-5, -5, -1, 0, 0, 7]]],
 gen=[{"seed": 2701, "count": 2, "args": [arr(100000, 1, 10, sorted=True)]},
      {"seed": 2702, "count": 1, "args": [arr(100000, 5, 5)]},
      {"seed": 2703, "count": 1, "args": [arr(100000, -1000000000, 1000000000, sorted=True)]}],
 cross=[{"seed": 261, "count": 250, "args": [arrr(0, 10, 1, 4, sorted=True)]},
        {"seed": 262, "count": 150, "args": [arrr(0, 6, 1, 2, sorted=True)]}],
 ref="""
    public ListNode removeAllRepeats(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode prev = dummy, cur = head;
        while (cur != null) {
            if (cur.next != null && cur.next.val == cur.val) {
                int repeated = cur.val;
                while (cur != null && cur.val == repeated) cur = cur.next;  // walk off the end of the whole run
                prev.next = cur;
            } else {
                prev = cur;
                cur = cur.next;
            }
        }
        return dummy.next;
    }""",
 brute="""
    public ListNode removeAllRepeats(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        Map<Integer, Integer> copies = new HashMap<>();         // count every value, ignoring that the chain is sorted
        for (int value : values) copies.merge(value, 1, Integer::sum);
        List<Integer> kept = new ArrayList<>();
        for (int value : values) if (copies.get(value) == 1) kept.add(value);
        return build(kept);
    }
""" + BUILD)

prob(slug="add-reversed-digits", stage=2, title="Add, Units Digit First", difficulty="Medium",
 whats="Digits stored least-significant first: add node by node with a carry (don't forget the final carry).",
 f=fn("addReversed", "ListNode", ("ListNode", "a"), ("ListNode", "b")),
 statement="""
A till adds two amounts that arrive digit by digit, units first, because that is the order its adding hardware wants them in.

Each node holds one digit, least significant first, so `[4,2]` stands for 24. A chain may end in nodes holding `0`; those are leading zeros of the number and do not change its value. Return the sum in the same form and with no leading zeros of its own, so the last node is not `0` unless the sum is `0` and the answer is the single node `[0]`.
""", constraints=["1 <= number of nodes in each chain <= 10^5", "0 <= node value <= 9"],
 hints=["The digits that have to be added together are the ones at the same distance from the front. How convenient is that?",
        "A column can produce two digits. What do you do with the second one, and when does it affect the answer's length?",
        "What if one chain runs out before the other, and what if something is still left over at the very end?"],
 trigger="“Numbers stored units first” → add column by column with a carry, building the answer as you go.",
 examples=[([[2, 4, 3], [5, 6, 4]], [7, 0, 8], "342 + 465 = 807."),
           ([[9, 9], [1]], [0, 0, 1], "99 + 1 = 100, and the last carry adds a node of its own."),
           ([[1, 0], [9]], [0, 1], "The 0 at the end of the first chain is a leading zero, so this is 1 + 9 = 10.")],
 tests=[[[0], [0]], [[0], [5]], [[5], [0]], [[9], [9]], [[1], [9, 9, 9]], [[0, 0], [0, 0, 0]]],
 gen=[{"seed": 2801, "count": 2, "args": [arr(100000, 0, 9), arr(100000, 0, 9)]},
      {"seed": 2802, "count": 1, "args": [arr(100000, 9, 9), K([1])]},
      {"seed": 2803, "count": 1, "args": [arr(100000, 0, 0), arr(100000, 0, 0)]},
      {"seed": 2804, "count": 1, "args": [arr(100000, 0, 9), arr(1, 0, 9)]}],
 cross=[{"seed": 271, "count": 250, "args": [arrr(1, 8, 0, 9), arrr(1, 8, 0, 9)]},
        {"seed": 272, "count": 150, "args": [arrr(1, 3, 0, 9), arrr(1, 3, 0, 9)]}],
 ref="""
    public ListNode addReversed(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy, lastReal = dummy;
        int carry = 0;
        while (a != null || b != null || carry != 0) {
            int sum = carry;
            if (a != null) {
                sum += a.val;
                a = a.next;
            }
            if (b != null) {
                sum += b.val;
                b = b.next;
            }
            tail.next = new ListNode(sum % 10);
            tail = tail.next;
            if (tail.val != 0) lastReal = tail;         // where the number really stops
            carry = sum / 10;
        }
        if (lastReal == dummy) return new ListNode(0);  // every column came out 0
        lastReal.next = null;                           // drop the leading zeros the inputs brought with them
        return dummy.next;
    }""",
 brute="""
    public ListNode addReversed(ListNode a, ListNode b) {
        List<Integer> x = digits(a), y = digits(b);     // school addition in two arrays
        List<Integer> sum = new ArrayList<>();
        int carry = 0;
        for (int i = 0; i < Math.max(x.size(), y.size()) || carry != 0; i++) {
            int column = carry + (i < x.size() ? x.get(i) : 0) + (i < y.size() ? y.get(i) : 0);
            sum.add(column % 10);
            carry = column / 10;
        }
        while (sum.size() > 1 && sum.get(sum.size() - 1) == 0) sum.remove(sum.size() - 1);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int digit : sum) {
            tail.next = new ListNode(digit);
            tail = tail.next;
        }
        return dummy.next;
    }

    private List<Integer> digits(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) out.add(c.val);
        return out;
    }""")

prob(slug="add-forward-digits", stage=2, title="Add, Most Significant First", difficulty="Medium",
 whats="Digits most-significant first: reverse both (or use stacks), add, reverse back. No leading zeros except the number 0.",
 f=fn("addForward", "ListNode", ("ListNode", "a"), ("ListNode", "b")),
 statement="""
The same two amounts arrive from a different device, this time with the most significant digit first, and the till still has to add them.

Each node holds one digit, most significant first, so `[2,4]` stands for 24. A chain may begin with nodes holding `0`; those are leading zeros and do not change the value. Return the sum in the same form and with no leading zeros of its own, so the first node is not `0` unless the sum is `0` and the answer is the single node `[0]`.
""", constraints=["1 <= number of nodes in each chain <= 10^5", "0 <= node value <= 9"],
 hints=["Addition starts at the units digit, which is now at the far end of each chain. What makes that awkward?",
        "You need the digits in the other order. Which rung gives you that, and what else could hand back items in reverse?",
        "The answer comes out units first. How can you build it the right way round without a second reversal pass?"],
 trigger="“Numbers stored most significant first” → reverse both chains (or push them on stacks), add, and build the answer backwards.",
 examples=[([[7, 2, 4], [4, 6, 5]], [1, 1, 8, 9], "724 + 465 = 1189, which is one digit longer than both."),
           ([[0, 5], [5]], [1, 0], "The first chain is 05, which is 5, and 5 + 5 = 10."),
           ([[0], [0]], [0], "")],
 tests=[[[9], [9]], [[9, 9, 9], [1]], [[1], [9, 9, 9]], [[0, 0], [0, 0, 0]], [[1, 0], [1, 0]], [[5], [5]]],
 gen=[{"seed": 2901, "count": 2, "args": [arr(100000, 0, 9), arr(100000, 0, 9)]},
      {"seed": 2902, "count": 1, "args": [arr(100000, 9, 9), K([1])]},
      {"seed": 2903, "count": 1, "args": [arr(100000, 0, 0), arr(100000, 0, 0)]},
      {"seed": 2904, "count": 1, "args": [arr(100000, 0, 9), arr(1, 0, 9)]}],
 cross=[{"seed": 281, "count": 250, "args": [arrr(1, 8, 0, 9), arrr(1, 8, 0, 9)]},
        {"seed": 282, "count": 150, "args": [arrr(1, 3, 0, 9), arrr(1, 3, 0, 9)]}],
 ref="""
    public ListNode addForward(ListNode a, ListNode b) {
        ListNode x = reverse(a), y = reverse(b);        // units digit first, as in the previous rung
        ListNode sum = null;
        int carry = 0;
        while (x != null || y != null || carry != 0) {
            int column = carry;
            if (x != null) {
                column += x.val;
                x = x.next;
            }
            if (y != null) {
                column += y.val;
                y = y.next;
            }
            ListNode node = new ListNode(column % 10);
            node.next = sum;                            // putting each digit in front is the reversal back
            sum = node;
            carry = column / 10;
        }
        while (sum.next != null && sum.val == 0) sum = sum.next;    // no leading zeros
        return sum;
    }
""" + REVERSE,
 brute="""
    public ListNode addForward(ListNode a, ListNode b) {
        List<Integer> x = digits(a), y = digits(b);     // school addition, right to left, in two arrays
        List<Integer> sum = new ArrayList<>();
        int carry = 0;
        for (int i = 0; i < Math.max(x.size(), y.size()) || carry != 0; i++) {
            int column = carry + (i < x.size() ? x.get(x.size() - 1 - i) : 0)
                               + (i < y.size() ? y.get(y.size() - 1 - i) : 0);
            sum.add(column % 10);
            carry = column / 10;
        }
        Collections.reverse(sum);                       // built units first, wanted the other way round
        int from = 0;
        while (from < sum.size() - 1 && sum.get(from) == 0) from++;
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int digit : sum.subList(from, sum.size())) {
            tail.next = new ListNode(digit);
            tail = tail.next;
        }
        return dummy.next;
    }

    private List<Integer> digits(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) out.add(c.val);
        return out;
    }""")

# ============================== Stage 4: harder lists ==============================
prob(slug="lru-cache", stage=3, title="Cache That Forgets the Oldest", difficulty="Medium",
 whats="HashMap for O(1) lookup plus a doubly linked list for recency order; the chain's last node is always the next to be evicted.",
 d=design("LRUCache", [("int", "capacity")],
          [("get", "int", [("int", "key")]), ("put", "void", [("int", "key"), ("int", "value")])]),
 statement="""
A map viewer keeps the image tiles it has drawn recently in memory. The cache holds at most `capacity` tiles, and when a new tile arrives and the cache is full, the tile that has gone unused for the longest time is thrown away.

Implement the cache. `get(key)` returns the value stored for that key, or `-1` when the key is not in the cache. `put(key, value)` stores a value, replacing whatever that key held before. A `get` that finds its key and *every* `put` count as using that key, which makes it the most recently used one. Both operations have to take constant time, whatever the capacity is.
""", constraints=["1 <= capacity <= 10^5", "at most 2 * 10^5 calls in total",
                  "1 <= key <= 10^6", "0 <= value <= 10^9"],
 hints=["Two questions have to be answered fast: where is this key, and which key is the oldest? Does one structure do both well?",
        "Using a key has to move it to the most recent end. In a chain, what do you need in order to unhook a node in constant time?",
        "Once a node has been unhooked and put back at the front, how do you still find it by its key next time?"],
 trigger="“Constant-time lookup plus an order that keeps changing” → a hash map of nodes in a doubly linked list.",
 examples=[([[["LRUCache", [2]], ["put", [1, 1]], ["put", [2, 2]], ["get", [1]], ["put", [3, 3]], ["get", [2]], ["get", [3]]]],
            [None, None, None, 1, None, -1, 3],
            "Reading key 1 makes it the most recent, so key 2 is the one thrown away when key 3 arrives."),
           ([[["LRUCache", [2]], ["put", [1, 1]], ["put", [2, 2]], ["put", [1, 9]], ["put", [3, 3]], ["get", [2]], ["get", [1]]]],
            [None, None, None, None, None, -1, 9],
            "Overwriting key 1 also counts as using it, so key 2 becomes the oldest and is evicted."),
           ([[["LRUCache", [1]], ["put", [1, 10]], ["put", [2, 20]], ["get", [1]]]],
            [None, None, None, -1],
            "A cache of one tile forgets the first key as soon as the second arrives.")],
 tests=[[[["LRUCache", [1]], ["get", [7]]]],
        [[["LRUCache", [2]], ["put", [1, 1]], ["get", [1]], ["get", [1]]]],
        [[["LRUCache", [1]], ["put", [1, 1]], ["put", [1, 2]], ["get", [1]]]],
        [[["LRUCache", [3]], ["put", [1, 1]], ["put", [2, 2]], ["put", [3, 3]], ["get", [1]], ["put", [4, 4]],
          ["get", [2]], ["get", [1]], ["get", [4]]]],
        [[["LRUCache", [2]], ["put", [1, 0]], ["put", [2, 0]], ["get", [3]], ["put", [3, 0]], ["get", [1]], ["get", [2]]]]],
 gen=[{"seed": 3001, "count": 1, "args": [ops(200000, "LRUCache",
        [{"name": "put", "weight": 2, "args": [I(1, 75000), I(0, 1000000000)]},
         {"name": "get", "weight": 3, "args": [I(1, 75000)]}], ctor_args=[K(50000)])]},
      {"seed": 3002, "count": 1, "args": [ops(200000, "LRUCache",
        [{"name": "put", "weight": 3, "args": [I(1, 1500), I(0, 1000000000)]},
         {"name": "get", "weight": 2, "args": [I(1, 1500)]}], ctor_args=[K(1000)])]}],
 cross=[{"seed": 291, "count": 250, "args": [ops(12, "LRUCache",
        [{"name": "put", "weight": 3, "args": [I(1, 4), I(1, 9)]},
         {"name": "get", "weight": 3, "args": [I(1, 4)]}], ctor_args=[I(1, 3)])]},
        {"seed": 292, "count": 150, "args": [ops(8, "LRUCache",
        [{"name": "put", "weight": 2, "args": [I(1, 3), I(1, 5)]},
         {"name": "get", "weight": 3, "args": [I(1, 3)]}], ctor_args=[K(1)])]}],
 ref="""
class LRUCache {

    /** A node of the recency chain, which is doubly linked so that any node can be unhooked at once. */
    private static final class Node {
        final int key;
        int value;
        Node prev, next;

        Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private final int capacity;
    private final Map<Integer, Node> byKey = new HashMap<>();
    private final Node front = new Node(0, 0), back = new Node(0, 0);   // guards: front.next is the newest

    public LRUCache(int capacity) {
        this.capacity = capacity;
        front.next = back;
        back.prev = front;
    }

    public int get(int key) {
        Node node = byKey.get(key);
        if (node == null) return -1;
        unhook(node);
        pushFront(node);
        return node.value;
    }

    public void put(int key, int value) {
        Node node = byKey.get(key);
        if (node != null) {
            node.value = value;
            unhook(node);
            pushFront(node);
            return;
        }
        if (byKey.size() == capacity) {
            Node oldest = back.prev;                // the node nobody has touched for the longest
            unhook(oldest);
            byKey.remove(oldest.key);
        }
        node = new Node(key, value);
        byKey.put(key, node);
        pushFront(node);
    }

    private void unhook(Node node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void pushFront(Node node) {
        node.next = front.next;
        node.prev = front;
        front.next.prev = node;
        front.next = node;
    }
}""",
 brute="""
class LRUCache {
    private final int capacity;
    private final List<int[]> entries = new ArrayList<>();      // oldest use first, searched from scratch every call

    public LRUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int at = indexOf(key);
        if (at < 0) return -1;
        int[] entry = entries.remove(at);
        entries.add(entry);
        return entry[1];
    }

    public void put(int key, int value) {
        int at = indexOf(key);
        if (at >= 0) entries.remove(at);
        else if (entries.size() == capacity) entries.remove(0);
        entries.add(new int[]{key, value});
    }

    private int indexOf(int key) {
        for (int i = 0; i < entries.size(); i++) if (entries.get(i)[0] == key) return i;
        return -1;
    }
}""")

prob(slug="sort-list", stage=3, title="Sort a Chain", difficulty="Medium",
 whats="Merge sort on a chain: middle, sort each half, merge the two; O(n log n) with no array copy.",
 f=fn("sortList", "ListNode", ("ListNode", "head")),
 statement="""
A log viewer reads entries as a chain in the order they happened to arrive and has to show them smallest first.

Return the first node of the chain sorted into non-decreasing order. The chain can hold 200000 nodes, so the work has to be O(n log n); anything that compares every pair is far too slow.
""", constraints=["0 <= number of nodes <= 2 * 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Which sorting method never needs to jump to the middle of the data, only to read it in order?",
        "Two rungs of stage 1 already give you the two halves and the way to put two sorted chains back together.",
        "Splitting has to actually produce two separate chains. What has to happen to the link at the split point?"],
 trigger="“Sort a linked chain in O(n log n)” → merge sort: split at the middle, sort both halves, merge them.",
 examples=[([[4, 2, 1, 3]], [1, 2, 3, 4], "The halves 4, 2 and 1, 3 are sorted and then merged."),
           ([[-1, 5, 3, 4, 0]], [-1, 0, 3, 4, 5], ""),
           ([[2, 1]], [1, 2], "")],
 tests=[[[]], [[1]], [[2, 1]], [[1, 1, 1]], [[5, 4, 3, 2, 1]], [[-1000000000, 1000000000, 0]]],
 gen=[{"seed": 3101, "count": 2, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 3102, "count": 1, "args": [arr(200000, 1, 3)]},
      {"seed": 3103, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True)]}],
 cross=[{"seed": 301, "count": 250, "args": [arrr(0, 10, -9, 9)]},
        {"seed": 302, "count": 150, "args": [arrr(0, 6, -3, 3)]}],
 ref="""
    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode slow = head, fast = head.next;         // fast starts one ahead so that two nodes really split
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = slow.next;
        slow.next = null;                               // cut, otherwise the halves are not separate chains
        return merge(sortList(head), sortList(second)); // the recursion is only log n deep
    }

    /** Merges two sorted chains, as in stage 1. */
    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;
        return dummy.next;
    }""",
 brute="""
    public ListNode sortList(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        for (int i = 1; i < values.size(); i++) {       // insertion sort: fine on paper, hopeless on 200000 values
            int value = values.get(i), j = i - 1;
            while (j >= 0 && values.get(j) > value) {
                values.set(j + 1, values.get(j));
                j--;
            }
            values.set(j + 1, value);
        }
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int value : values) {
            tail.next = new ListNode(value);
            tail = tail.next;
        }
        return dummy.next;
    }""")

prob(slug="merge-k-lists", stage=3, title="Merge Many Sorted Chains", difficulty="Hard",
 whats="A min-heap of the k current front nodes (or merging in pairs) gives O(N log k) instead of O(N k).",
 f=fn("mergeK", "ListNode", ("ListNode[]", "lists")),
 statement="""
A news reader keeps one chain of articles per source, each already sorted by timestamp, and wants to show a single chain in timestamp order.

Return the first node of one sorted chain holding every node of every input chain. Some of the chains may be empty, and so may `lists` itself. There can be 20000 chains, so merging them one after another is too slow.
""", constraints=["0 <= lists.length <= 2 * 10^4", "the chains hold at most 2 * 10^5 nodes in total",
                  "each chain is sorted in non-decreasing order", "-10^9 <= node value <= 10^9"],
 hints=["The next node of the answer is always one of the chains' front nodes. How many candidates is that, and what do you need from them?",
        "Which structure hands you the smallest of a changing collection, and how does the collection change after you take one?",
        "Merging two chains at a time is already solved. If you did it in pairs instead of one by one, how many rounds would you need?"],
 trigger="“Merge k sorted sequences” → a heap of the k current fronts, or halve the number of chains round by round.",
 examples=[([[[1, 4, 5], [1, 3, 4], [2, 6]]], [1, 1, 2, 3, 4, 4, 5, 6], "Three sources interleaved by timestamp."),
           ([[[], [1]]], [1], "An empty chain contributes nothing."),
           ([[[5]]], [5], "A single chain comes back as it is.")],
 tests=[[[]], [[[]]], [[[], []]], [[[], [2], []]], [[[2, 2], [2], [1, 3]]], [[[-1000000000], [1000000000]]]],
 gen=[{"seed": 3201, "count": 2, "args": [grid(20000, 10, -1000000000, 1000000000)]},
      {"seed": 3202, "count": 1, "args": [matrix(20000, 1, -1000000000, 1000000000)]},
      {"seed": 3203, "count": 1, "args": [grid(100, 2000, -1000000000, 1000000000)]}],
 cross=[{"seed": 311, "count": 150, "args": [grid(4, 3, -9, 9)]},
        {"seed": 312, "count": 60, "args": [matrix(3, 1, -5, 5)]},
        {"seed": 313, "count": 50, "args": [grid(1, 4, -3, 3)]}],
 ref="""
    public ListNode mergeK(ListNode[] lists) {
        PriorityQueue<ListNode> fronts = new PriorityQueue<>((p, q) -> Integer.compare(p.val, q.val));
        for (ListNode list : lists) if (list != null) fronts.add(list);      // at most k nodes are ever in the heap
        ListNode dummy = new ListNode(0), tail = dummy;
        while (!fronts.isEmpty()) {
            ListNode smallest = fronts.poll();
            tail.next = smallest;
            tail = smallest;
            if (smallest.next != null) fronts.add(smallest.next);            // that chain's new front
        }
        tail.next = null;
        return dummy.next;
    }""",
 brute="""
    public ListNode mergeK(ListNode[] lists) {
        ListNode all = null;
        for (ListNode list : lists) all = merge(all, list);     // walks everything merged so far, every single time
        return all;
    }

    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;
        return dummy.next;
    }""")

prob(slug="reverse-k-groups", stage=3, title="Reverse Every Group of k", difficulty="Hard",
 whats="Check that k nodes exist, reverse them, link the previous group's tail; a short final group stays as it is.",
 f=fn("reverseKGroup", "ListNode", ("ListNode", "head"), ("int", "k")),
 statement="""
A tape drive writes records in blocks of `k`, and every block comes back off the tape in reverse order.

Return the first node of the chain with each group of `k` consecutive nodes reversed, taking the groups from the front. If fewer than `k` nodes are left at the end, that last short group stays exactly as it is. Rewire the links; no value may move from the node holding it.
""", constraints=["0 <= number of nodes <= 10^5", "1 <= k <= 10^5", "-10^9 <= node value <= 10^9"],
 hints=["Before you reverse anything, what do you have to find out about the nodes in front of you?",
        "Once a group has been turned round, two links point at the wrong place. Which nodes hold them?",
        "Which node of the group you have just finished is the one the next group has to hang off?"],
 trigger="“Reverse in blocks of k” → count k ahead first, reverse the block, then sew it to the block before.",
 examples=[([[1, 2, 3, 4, 5], 2], [2, 1, 4, 3, 5], "Two full groups turn round, and the lone 5 stays put."),
           ([[1, 2, 3, 4, 5], 3], [3, 2, 1, 4, 5], "Only one full group of three exists."),
           ([[1, 2, 3], 1], [1, 2, 3], "Groups of one change nothing.")],
 tests=[[[], 1], [[1], 1], [[1], 2], [[1, 2, 3], 5], [[4, 4, 4, 4], 2], [[1, 2, 3, 4, 5, 6], 3]],
 gen=[{"seed": 3301, "count": 2, "args": [arr(100000, -1000000000, 1000000000), I(1, 1000)]},
      {"seed": 3302, "count": 1, "args": [arr(100000, 1, 9), K(1)]},
      {"seed": 3303, "count": 1, "args": [arr(100000, 1, 9), K(100000)]},
      {"seed": 3304, "count": 1, "args": [arr(100000, 1, 9), K(3)]}],
 cross=[{"seed": 321, "count": 250, "args": [arrr(0, 10, -9, 9), I(1, 5)]},
        {"seed": 322, "count": 150, "args": [arrr(0, 4, -3, 3), I(1, 3)]}],
 ref="""
    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode groupPrev = dummy;                     // the node the next group hangs off
        while (true) {
            ListNode check = groupPrev;
            for (int i = 0; i < k && check != null; i++) check = check.next;
            if (check == null) break;                   // fewer than k nodes left: leave them alone
            ListNode prev = check.next, cur = groupPrev.next;
            ListNode groupTail = cur;                   // the group's first node becomes its last
            for (int i = 0; i < k; i++) {
                ListNode next = cur.next;
                cur.next = prev;
                prev = cur;
                cur = next;
            }
            groupPrev.next = prev;
            groupPrev = groupTail;
        }
        return dummy.next;
    }""",
 brute="""
    public ListNode reverseKGroup(ListNode head, int k) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        for (int from = 0; from + k <= values.size(); from += k)        // reverse each full block in the copy
            Collections.reverse(values.subList(from, from + k));
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int value : values) {
            tail.next = new ListNode(value);
            tail = tail.next;
        }
        return dummy.next;
    }""")

prob(slug="max-twin-sum", stage=3, title="Best Pair From Both Ends", difficulty="Medium",
 whats="Even length: node i pairs with node n−1−i. Reverse the second half and walk both halves together.",
 f=fn("maxTwinSum", "int", ("ListNode", "head")),
 statement="""
A relay team is stored as a chain and is paired off from the two ends inwards: the first runner with the last, the second with the second to last, and so on. The chain always holds an even number of runners, and a pair's strength is the two values added together.

Return the largest pair strength. Aim for a constant amount of extra memory rather than copying the values into an array.
""", constraints=["2 <= number of nodes <= 10^5", "the number of nodes is even", "1 <= node value <= 10^5"],
 hints=["Which node is the partner of the first one, and which is the partner of the second?",
        "Walking from the back is impossible, so what would you like the back half of the chain to look like?",
        "Once you have both halves to walk, how many pairs are there and when do you stop?"],
 trigger="“Pair the ends of a chain inwards” → split at the middle, reverse the back half, walk both halves in step.",
 examples=[([[5, 4, 2, 1]], 6, "5 + 1 and 4 + 2 both make 6."),
           ([[4, 2, 2, 3]], 7, "4 + 3 beats 2 + 2."),
           ([[1, 100000]], 100001, "")],
 tests=[[[1, 1]], [[1, 2]], [[7, 7, 7, 7]], [[1, 2, 3, 4, 5, 6]], [[100000, 1, 1, 100000]], [[5, 1, 1, 1, 1, 5]]],
 gen=[{"seed": 3401, "count": 2, "args": [arr(100000, 1, 100000)]},
      {"seed": 3402, "count": 1, "args": [arr(100000, 7, 7)]},
      {"seed": 3403, "count": 1, "args": [arr(100000, 1, 2)]}],
 cross=[{"seed": 331, "count": 100, "args": [arr(8, 1, 20)]},
        {"seed": 332, "count": 80, "args": [arr(2, 1, 9)]},
        {"seed": 333, "count": 80, "args": [arr(6, 1, 5)]}],
 ref="""
    public int maxTwinSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {      // an even length leaves slow on the back half's first node
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode back = reverse(slow);
        int best = 0;
        for (ListNode a = head, b = back; b != null; a = a.next, b = b.next) best = Math.max(best, a.val + b.val);
        return best;
    }
""" + REVERSE,
 brute="""
    public int maxTwinSum(ListNode head) {
        List<Integer> values = new ArrayList<>();        // copy it out and index from both ends
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        int best = 0;
        for (int i = 0; i < values.size() / 2; i++)
            best = Math.max(best, values.get(i) + values.get(values.size() - 1 - i));
        return best;
    }""")


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "linked-list", "stage": p["stage"], "order": i, "title": p["title"],
                "difficulty": p["difficulty"], "whatsNew": p["whats"]}
        if p.get("d"):
            meta["design"] = p["d"]
        else:
            if p.get("out") is not None:
                p["f"]["outputArg"] = p["out"]
            meta["function"] = p["f"]
        if p.get("cycle"): meta["cycle"] = p["cycle"]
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
                # a design problem's body already declares its own class
                f.write("import java.util.*;\n\n" + (body.strip() + "\n" if p.get("d")
                                                     else "class Solution {" + body.rstrip() + "\n}\n"))
        tests = {"examples": [{"input": a, "output": o, **({"explanation": e} if e else {})} for a, o, e in p["examples"]],
                 "tests": [{"input": t} for t in p["tests"]],
                 "generated": p["gen"], "crosscheck": p["cross"]}
        with open(os.path.join(d, "tests.json"), "w", encoding="utf-8") as f:
            json.dump(tests, f, ensure_ascii=False, separators=(",", ":"))
    print(len(P), "problems written")

if __name__ == "__main__":
    main()
