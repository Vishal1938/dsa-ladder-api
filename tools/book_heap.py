"""Authoring source for the Heaps / Priority Queue problem book.
Run:  python3 tools/book_heap.py   -> writes problems/heap/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs.
Fifteen rungs have a brute that `JudgeCli judge <slug> submit` must reject; only smash-stones, kth-largest,
k-closest-points, reorganize-letters, task-cooldown and happy-string have one that is meant to pass (sorting or a
26-letter scan is fast enough there).

Two rungs are class-style ("design") problems: their single test argument is the list of calls to make. The "ops"
generator starts its size counter at 0 even when the constructor is handed data, so KthLargest is given a `nums` long
enough that every generated `add` is legal without a needsSize, while MedianFinder guards findMedian with needsSize 1.
Crosscheck inputs stay at n <= 8 for the two rungs whose brute enumerates subsets (course-deadlines,
best-subsequence-score), which makes those exact there and hopeless on the big tests.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "heap")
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

def S(n, alpha):
    return {"kind": "string", "n": n, "alphabet": alpha}

def Sr(nmin, nmax, alpha):
    return {"kind": "string", "nMin": nmin, "nMax": nmax, "alphabet": alpha}

def matrix(rows, cols, lo, hi):
    return {"kind": "intMatrix", "rows": rows, "cols": cols, "min": lo, "max": hi}

def grid(rows, cols, lo, hi):
    """rows arrays of cols values, each one ascending (sortedGrid also sorts the columns, which is harmless here)."""
    return {"kind": "sortedGrid", "rows": rows, "cols": cols, "min": lo, "max": hi}

def meetings(q, max_gap, min_len, max_len):
    return {"kind": "meetings", "q": q, "maxGap": max_gap, "minLen": min_len, "maxLen": max_len}

def ops(count, ctor, methods, ctor_args=()):
    return {"kind": "ops", "count": count, "ctor": ctor, "ctorArgs": list(ctor_args), "methods": methods}

# ============================== Stage 1: basic heap use ==============================
prob(slug="smash-stones", stage=0, title="Smash the Two Heaviest", difficulty="Easy",
 whats="Simulate with a max-heap: take the two heaviest, put the difference back if it is not zero.",
 f=fn("lastStone", "int", ("int[]", "stones")),
 statement="""
A quarry crushes rock by lifting the two heaviest blocks into the press. Equal blocks destroy each other completely; otherwise the lighter one is destroyed and the heavier one comes out reduced by the lighter one's weight.

The yard repeats this while two or more blocks remain. Return the weight of the block left at the end, or `0` if nothing is left.
""", constraints=["1 <= stones.length <= 10^5", "1 <= stones[i] <= 1000"],
 hints=["Which two blocks does the next smash involve, and how would you get hold of them quickly?",
        "After a smash, what goes back into the yard?",
        "When does the process stop, and what are the two possible endings?"],
 trigger="“Repeatedly take the largest (and modify)” → keep everything in a max-heap.",
 examples=[([[5, 3, 9, 4]], 3, "9 and 5 leave 4; that 4 and the other 4 destroy each other; the 3 is left."),
           ([[6, 6]], 0, "Equal blocks destroy each other and nothing remains."),
           ([[10]], 10, "")],
 tests=[[[1]], [[1, 1]], [[1, 2]], [[1000, 1000, 1000]], [[2, 2, 2, 2, 2]], [[1000, 1, 1]]],
 gen=[{"seed": 1101, "count": 1, "args": [arr(100000, 1, 1000)]},
      {"seed": 1102, "count": 1, "args": [arr(100000, 7, 7)]},
      {"seed": 1103, "count": 1, "args": [arr(100000, 1, 2)]},
      {"seed": 1104, "count": 1, "args": [arr(99999, 1, 1000)]}],
 cross=[{"seed": 101, "count": 150, "args": [arrr(1, 8, 1, 9)]},
        {"seed": 102, "count": 100, "args": [arrr(1, 6, 1, 3)]}],
 ref="""
    public int lastStone(int[] stones) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int weight : stones) heap.add(weight);
        while (heap.size() > 1) {
            int heaviest = heap.poll(), next = heap.poll();
            if (heaviest != next) heap.add(heaviest - next);
        }
        return heap.isEmpty() ? 0 : heap.poll();
    }""",
 brute="""
    public int lastStone(int[] stones) {
        TreeMap<Integer, Integer> yard = new TreeMap<>();        // a counted set, read from the top each time
        for (int weight : stones) yard.merge(weight, 1, Integer::sum);
        int left = stones.length;
        while (left > 1) {
            int heaviest = take(yard);
            int next = take(yard);
            left -= 2;
            if (heaviest != next) {
                yard.merge(heaviest - next, 1, Integer::sum);
                left++;
            }
        }
        return left == 0 ? 0 : yard.lastKey();
    }

    /** Removes and returns the largest weight in the yard. */
    private int take(TreeMap<Integer, Integer> yard) {
        int weight = yard.lastKey();
        if (yard.merge(weight, -1, Integer::sum) == 0) yard.remove(weight);
        return weight;
    }""")

prob(slug="kth-largest", stage=0, title="The k-th Largest Reading", difficulty="Medium",
 whats="A MIN-heap holding only k values: once it is full, its top is the k-th largest.",
 f=fn("kthLargest", "int", ("int[]", "nums"), ("int", "k")),
 statement="""
A lab keeps thousands of measurements and the report needs the `k`-th largest of them. Repeated values each count separately, so in `[8, 8, 3]` the second largest is `8`.

Return the `k`-th largest value in `nums`.
""", constraints=["1 <= k <= nums.length <= 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Sorting everything answers it. Which part of that work is wasted if k is small?",
        "Suppose you keep only k values as you walk the list. Which k should they be?",
        "If you are holding the k largest so far, which one of them is the answer, and which should leave when a new value arrives?"],
 trigger="“k-th largest / k smallest” → a heap holding only k items, with the losing end on top.",
 examples=[([[6, 1, 9, 4, 9], 2], 9, "The values in order are 9, 9, 6, 4, 1, and repeats count separately."),
           ([[7, 2, 5], 3], 2, "The third largest is the smallest of the three."),
           ([[4], 1], 4, "")],
 tests=[[[1], 1], [[2, 1], 1], [[2, 1], 2], [[5, 5, 5], 2], [[-1000000000, 1000000000], 1], [[3, 1, 4, 1, 5], 4]],
 gen=[{"seed": 1201, "count": 1, "args": [arr(100000, -1000000000, 1000000000), I(1, 100000)]},
      {"seed": 1202, "count": 1, "args": [arr(100000, 1, 3), I(1, 100000)]},
      {"seed": 1203, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(1)]},
      {"seed": 1204, "count": 1, "args": [arr(100000, -1000000000, 1000000000), K(100000)]}],
 cross=[{"seed": 111, "count": 150, "args": [arr(8, 1, 20), I(1, 8)]},
        {"seed": 112, "count": 100, "args": [arr(3, 1, 3), I(1, 3)]}],
 ref="""
    public int kthLargest(int[] nums, int k) {
        PriorityQueue<Integer> best = new PriorityQueue<>();     // the k largest so far, smallest on top
        for (int value : nums) {
            best.add(value);
            if (best.size() > k) best.poll();                    // the smallest of k + 1 cannot be the answer
        }
        return best.peek();
    }""",
 brute="""
    public int kthLargest(int[] nums, int k) {
        int[] sorted = nums.clone();                             // sort the lot and count in from the top
        Arrays.sort(sorted);
        return sorted[sorted.length - k];
    }""")

prob(slug="kth-largest-stream", stage=0, title="k-th Largest as Scores Arrive", difficulty="Easy",
 whats="The same size-k min-heap, kept alive between calls instead of rebuilt.",
 d=design("KthLargest", [("int", "k"), ("int[]", "nums")],
          [("add", "int", [("int", "val")])]),
 statement="""
A game shows the `k`-th best score on a board that updates as results come in. The board starts with the scores already recorded, and every new result has to be answered straight away.

Implement the class: the constructor takes `k` and the scores so far, and `add` records one more score and returns the `k`-th largest of everything seen, repeats counting separately. The starting list holds at least `k - 1` scores, so by the time any `add` returns there are always at least `k` scores in the stream.
""", constraints=["1 <= k <= 10^5", "k - 1 <= nums.length <= 10^5", "at most 10^5 calls to add",
                  "-10^9 <= nums[i], val <= 10^9"],
 hints=["Re-sorting the whole board on every result works. What does it repeat that it already knew?",
        "Which scores could ever become the answer later, and which can be thrown away for good?",
        "If you keep exactly k scores between calls, what does a new score have to do to get in?"],
 trigger="“k-th largest of a growing stream” → keep a size-k heap alive across the calls.",
 examples=[([[["KthLargest", [3, [4, 5, 8, 2]]], ["add", [3]], ["add", [5]], ["add", [10]], ["add", [9]], ["add", [4]]]],
            [None, 4, 5, 5, 8, 8],
            "After the 5 is added the scores are 8, 5, 5, 4, 3, 2, so the third best is 5."),
           ([[["KthLargest", [1, []]], ["add", [7]], ["add", [3]]]], [None, 7, 7],
            "With k = 1 the answer is simply the best score so far."),
           ([[["KthLargest", [2, [5]]], ["add", [1]], ["add", [6]]]], [None, 1, 5], "")],
 tests=[[[["KthLargest", [1, [9]]], ["add", [2]]]],
        [[["KthLargest", [2, [1, 1]]], ["add", [1]], ["add", [1]]]],
        [[["KthLargest", [3, [-5, -5]]], ["add", [-5]], ["add", [0]]]],
        [[["KthLargest", [1, []]], ["add", [-1000000000]], ["add", [1000000000]]]],
        [[["KthLargest", [4, [2, 4, 6]]], ["add", [8]], ["add", [1]], ["add", [5]]]]],
 gen=[{"seed": 1301, "count": 1, "args": [ops(100000, "KthLargest",
        [{"name": "add", "weight": 1, "args": [I(-1000000000, 1000000000)]}],
        ctor_args=[K(50000), arr(50000, -1000000000, 1000000000)])]},
      {"seed": 1302, "count": 1, "args": [ops(100000, "KthLargest",
        [{"name": "add", "weight": 1, "args": [I(1, 100)]}],
        ctor_args=[K(49999), arr(50000, 1, 100)])]}],
 cross=[{"seed": 121, "count": 150, "args": [ops(12, "KthLargest",
        [{"name": "add", "weight": 1, "args": [I(1, 20)]}], ctor_args=[I(1, 3), arr(3, 1, 20)])]},
        {"seed": 122, "count": 100, "args": [ops(6, "KthLargest",
        [{"name": "add", "weight": 1, "args": [I(1, 5)]}], ctor_args=[K(1), arr(1, 1, 5)])]}],
 ref="""
class KthLargest {
    private final int k;
    private final PriorityQueue<Integer> best = new PriorityQueue<>();   // the k largest scores, smallest on top

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int score : nums) offer(score);
    }

    public int add(int val) {
        offer(val);
        return best.peek();
    }

    private void offer(int score) {
        best.add(score);
        if (best.size() > k) best.poll();
    }
}""",
 brute="""
class KthLargest {
    private final int k;
    private final List<Integer> scores = new ArrayList<>();             // everything, re-sorted on every call

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int score : nums) scores.add(score);
    }

    public int add(int val) {
        scores.add(val);
        List<Integer> sorted = new ArrayList<>(scores);
        Collections.sort(sorted);
        return sorted.get(sorted.size() - k);
    }
}""")

prob(slug="k-closest-points", stage=0, title="The k Nearest Sites", difficulty="Medium",
 whats="A max-heap of size k, so the farthest of the k kept is the one that leaves.",
 f=fn("kClosest", "int[][]", ("int[][]", "points"), ("int", "k")),
 statement="""
A delivery hub at the origin wants the `k` nearest drop-off sites from its list of coordinates.

Return those `k` sites. To make the answer unique, order it by squared distance from the origin ascending, then by `x` ascending, then by `y` ascending.
""", constraints=["1 <= k <= points.length <= 10^5", "-10^4 <= points[i][0], points[i][1] <= 10^4",
                  "points[i] has exactly two values, x and y"],
 hints=["Comparing distances needs no square root. What can you compare instead?",
        "If you are holding the k nearest found so far and a new site arrives, which of the k + 1 is certainly not needed?",
        "Which end of your k sites do you therefore need to reach quickly?"],
 trigger="“k closest / k smallest by a score” → a heap of size k ordered so the worst kept item is on top.",
 examples=[([[[1, 3], [-2, 2], [5, 8], [0, 1]], 2], [[0, 1], [-2, 2]],
            "Squared distances are 10, 8, 89 and 1, so the nearest two are [0,1] and [-2,2]."),
           ([[[1, 0], [0, 1]], 2], [[0, 1], [1, 0]],
            "Both are at squared distance 1, so the smaller x comes first."),
           ([[[3, 4]], 1], [[3, 4]], "")],
 tests=[[[[0, 0]], 1], [[[1, 1], [1, 1]], 2], [[[2, 0], [0, 2]], 1], [[[10000, 10000], [-10000, -10000]], 2],
        [[[1, 2], [2, 1], [1, 1]], 2], [[[0, 5], [5, 0], [3, 4]], 3]],
 gen=[{"seed": 1401, "count": 1, "args": [matrix(100000, 2, -10000, 10000), I(1, 100000)]},
      {"seed": 1402, "count": 1, "args": [matrix(100000, 2, -3, 3), I(1, 100000)]},
      {"seed": 1403, "count": 1, "args": [matrix(100000, 2, -10000, 10000), K(1)]},
      {"seed": 1404, "count": 1, "args": [matrix(100000, 2, -10000, 10000), K(100000)]}],
 cross=[{"seed": 131, "count": 150, "args": [matrix(8, 2, -5, 5), I(1, 8)]},
        {"seed": 132, "count": 100, "args": [matrix(4, 2, -2, 2), I(1, 4)]}],
 ref="""
    public int[][] kClosest(int[][] points, int k) {
        // farthest of the k kept on top, so one poll drops the site that can no longer belong
        PriorityQueue<int[]> kept = new PriorityQueue<>((p, q) -> compare(q, p));
        for (int[] point : points) {
            kept.add(point);
            if (kept.size() > k) kept.poll();
        }
        int[][] out = kept.toArray(new int[0][]);
        Arrays.sort(out, (p, q) -> compare(p, q));
        return out;
    }

    /** By squared distance, then x, then y. */
    private int compare(int[] p, int[] q) {
        long dp = (long) p[0] * p[0] + (long) p[1] * p[1], dq = (long) q[0] * q[0] + (long) q[1] * q[1];
        if (dp != dq) return Long.compare(dp, dq);
        if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
        return Integer.compare(p[1], q[1]);
    }""",
 brute="""
    public int[][] kClosest(int[][] points, int k) {
        int[][] sorted = points.clone();                         // order the whole list and cut the front off
        Arrays.sort(sorted, (p, q) -> {
            long dp = (long) p[0] * p[0] + (long) p[1] * p[1], dq = (long) q[0] * q[0] + (long) q[1] * q[1];
            if (dp != dq) return Long.compare(dp, dq);
            if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
            return Integer.compare(p[1], q[1]);
        });
        return Arrays.copyOf(sorted, k);
    }""")

prob(slug="halve-to-half", stage=0, title="Halve the Biggest Load", difficulty="Medium",
 whats="Each step halves the current largest value, so the heap has to be re-ordered after every change.",
 f=fn("minHalvings", "int", ("int[]", "nums")),
 statement="""
A data centre has to cut its total load to at most half of what it is now. In one move an operator picks any job and halves its load exactly — halves may be fractional.

Always halving the largest job is optimal. Return the fewest moves needed for the total to drop to at most half the starting total.
""", constraints=["1 <= nums.length <= 10^5", "1 <= nums[i] <= 10^7"],
 hints=["One move reduces the total by half of whatever job you picked. Which job gives you the biggest reduction?",
        "After a job is halved it may still be the biggest. What does that mean for how you store the jobs?",
        "Halves need not be whole numbers; what should you keep the loads in?"],
 trigger="“Repeatedly change the largest item until a total is reached” → a max-heap, pushing the changed value back.",
 examples=[([[8, 19, 4, 2, 10]], 4, "The total 43 has to reach 21.5; halving 19, then 10, then 9.5, then 8 leaves 19.75."),
           ([[1]], 1, "One halving takes the total from 1 to 0.5, which is exactly half."),
           ([[2, 2]], 2, "")],
 tests=[[[1, 1]], [[10000000]], [[1, 1, 1]], [[10000000, 1]], [[5, 5, 5, 5]], [[3, 1]]],
 gen=[{"seed": 1501, "count": 1, "args": [arr(100000, 1, 10000000)]},
      {"seed": 1502, "count": 1, "args": [arr(100000, 10000000, 10000000)]},
      {"seed": 1503, "count": 1, "args": [arr(100000, 1, 10)]},
      {"seed": 1504, "count": 1, "args": [arr(99999, 1, 10000000)]}],
 cross=[{"seed": 141, "count": 150, "args": [arrr(1, 8, 1, 50)]},
        {"seed": 142, "count": 100, "args": [arrr(1, 5, 1, 8)]}],
 ref="""
    public int minHalvings(int[] nums) {
        PriorityQueue<Double> heap = new PriorityQueue<>(Comparator.reverseOrder());
        double total = 0;
        for (int load : nums) {
            heap.add((double) load);
            total += load;
        }
        double target = total / 2;
        int moves = 0;
        while (total > target) {
            double half = heap.poll() / 2;                       // halving is exact in binary floating point
            total -= half;
            heap.add(half);
            moves++;
        }
        return moves;
    }""",
 brute="""
    public int minHalvings(int[] nums) {
        double[] loads = new double[nums.length];
        double total = 0;
        for (int i = 0; i < nums.length; i++) {
            loads[i] = nums[i];
            total += nums[i];
        }
        double target = total / 2;
        int moves = 0;
        while (total > target) {
            int biggest = 0;                                     // look through every job, every single move
            for (int i = 1; i < loads.length; i++) if (loads[i] > loads[biggest]) biggest = i;
            double half = loads[biggest] / 2;
            loads[biggest] = half;
            total -= half;
            moves++;
        }
        return moves;
    }""")

# ============================== Stage 2: greedy with a heap ==============================
prob(slug="reorganize-letters", stage=1, title="No Two Neighbours Alike", difficulty="Medium",
 whats="Always place the commonest letter that is not the one you just placed.",
 f=fn("reorganize", "String", ("String", "s")),
 statement="""
A shelf is being stocked with crates of several kinds, and two crates of the same kind must never stand next to each other.

Rearrange the letters of `s` so that no two neighbours are equal, and return the result. To make the answer unique, always take the letter with the most copies left that differs from the one just placed, and on equal counts take the letter that comes earlier in the alphabet. Return `""` if no arrangement exists.
""", constraints=["1 <= s.length <= 10^5", "s consists of lowercase English letters"],
 hints=["Which letter is the one that causes trouble, and what does that say about where it has to go?",
        "At each position you want the commonest letter that is not the previous one. How do you get it quickly?",
        "When is it simply impossible, and how would your method notice?"],
 trigger="“Spread equal items apart” → repeatedly take the commonest one that is not the last placed.",
 examples=[(["aab"], "aba", "The two a's have to sit either side of the b."),
           (["aaab"], "", "Four letters cannot separate three a's."),
           (["vvwwx"], "vwvwx", "v and w are tied on two copies each, so the earlier letter v goes first.")],
 tests=[["a"], ["aa"], ["ab"], ["aabb"], ["aaabc"], ["zzyy"]],
 gen=[{"seed": 1601, "count": 1, "args": [S(100000, "ab")]},
      {"seed": 1602, "count": 1, "args": [S(100000, "a")]},
      {"seed": 1603, "count": 1, "args": [S(100000, "abcdefghijklmnopqrstuvwxyz")]},
      {"seed": 1604, "count": 1, "args": [S(99999, "aab")]}],
 cross=[{"seed": 151, "count": 150, "args": [Sr(1, 8, "ab")]},
        {"seed": 152, "count": 100, "args": [Sr(1, 8, "abc")]}],
 ref="""
    public String reorganize(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        // most copies first, and on a tie the earlier letter
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[1] != q[1] ? q[1] - p[1] : p[0] - q[0]);
        for (int letter = 0; letter < 26; letter++) if (count[letter] > 0) heap.add(new int[]{letter, count[letter]});
        StringBuilder out = new StringBuilder(s.length());
        int[] justPlaced = null;                                 // held back for exactly one turn
        while (!heap.isEmpty()) {
            int[] best = heap.poll();
            out.append((char) ('a' + best[0]));
            best[1]--;
            if (justPlaced != null) heap.add(justPlaced);
            justPlaced = best[1] > 0 ? best : null;
        }
        return justPlaced == null ? out.toString() : "";         // a letter left over cannot be placed anywhere
    }""",
 brute="""
    public String reorganize(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        StringBuilder out = new StringBuilder(s.length());
        int previous = -1;
        for (int placed = 0; placed < s.length(); placed++) {
            int pick = -1;                                       // look through all 26 letters at every position
            for (int letter = 0; letter < 26; letter++) {
                if (letter == previous || count[letter] == 0) continue;
                if (pick < 0 || count[letter] > count[pick]) pick = letter;
            }
            if (pick < 0) return "";
            out.append((char) ('a' + pick));
            count[pick]--;
            previous = pick;
        }
        return out.toString();
    }""")

prob(slug="task-cooldown", stage=1, title="Jobs With a Cooldown", difficulty="Medium",
 whats="The commonest job decides the schedule: it sets a frame of (maxCount − 1) gaps that everything else fills.",
 f=fn("leastIntervals", "int", ("char[]", "tasks"), ("int", "n")),
 statement="""
A machine runs one job per minute, and after running a job of some kind it must wait at least `n` minutes before running that kind again. It may also stand idle.

Return the fewest minutes needed to run every job in `tasks`.
""", constraints=["1 <= tasks.length <= 10^4", "tasks[i] is an uppercase English letter", "0 <= n <= 100"],
 hints=["Which kind of job is the hardest to fit in, and why?",
        "Think of the commonest job laid out with exactly n minutes between its runs. How many minutes does that frame span, and what can go in the gaps?",
        "What if there are so many other jobs that the gaps overflow?"],
 trigger="“Same item needs a cooldown” → count the commonest, lay out its frame, fill the gaps.",
 examples=[(["PPQQR", 2], 5, "P Q R P Q uses five minutes and keeps the two P's three apart."),
           (["XXXXYZ", 3], 13, "Four X's need three waits of three minutes between them, and only two jobs can fill those gaps."),
           (["MNOP", 0], 4, "No cooldown, so the jobs simply run one after another.")],
 tests=[["A", 0], ["A", 100], ["AA", 1], ["AB", 5], ["AAABBB", 0], ["ABCDEFGHIJKLMNOPQRSTUVWXYZ", 1]],
 gen=[{"seed": 1701, "count": 1, "args": [S(10000, "AB"), I(0, 100)]},
      {"seed": 1702, "count": 1, "args": [S(10000, "A"), K(100)]},
      {"seed": 1703, "count": 1, "args": [S(10000, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"), I(0, 100)]},
      {"seed": 1704, "count": 1, "args": [S(10000, "ABC"), K(2)]}],
 cross=[{"seed": 161, "count": 150, "args": [Sr(1, 8, "AB"), I(0, 4)]},
        {"seed": 162, "count": 100, "args": [Sr(1, 8, "ABC"), I(0, 3)]}],
 ref="""
    public int leastIntervals(char[] tasks, int n) {
        int[] count = new int[26];
        for (char task : tasks) count[task - 'A']++;
        int most = 0, tied = 0;
        for (int kind = 0; kind < 26; kind++) most = Math.max(most, count[kind]);
        for (int kind = 0; kind < 26; kind++) if (count[kind] == most) tied++;
        // the frame of the commonest job, or just the jobs themselves when the gaps are already full
        return Math.max(tasks.length, (most - 1) * (n + 1) + tied);
    }""",
 brute="""
    public int leastIntervals(char[] tasks, int n) {
        int[] count = new int[26];
        int[] readyAt = new int[26];                             // the first minute each kind may run again
        int left = tasks.length;
        for (char task : tasks) count[task - 'A']++;
        int minute = 0;
        while (left > 0) {                                       // walk the clock one minute at a time
            minute++;
            int pick = -1;
            for (int kind = 0; kind < 26; kind++) {
                if (count[kind] == 0 || readyAt[kind] > minute) continue;
                if (pick < 0 || count[kind] > count[pick]) pick = kind;
            }
            if (pick < 0) continue;                              // nothing may run: stand idle
            count[pick]--;
            readyAt[pick] = minute + n + 1;
            left--;
        }
        return minute;
    }""")

prob(slug="happy-string", stage=1, title="Never Three in a Row", difficulty="Medium",
 whats="Take the letter with the most left, unless using it would make three in a row — then take the next best.",
 f=fn("longestHappy", "String", ("int", "a"), ("int", "b"), ("int", "c")),
 statement="""
A florist arranges three kinds of flower in a long row for a window display, and three of the same kind side by side looks wrong.

You have `a` flowers of kind `a`, `b` of kind `b` and `c` of kind `c`, and need not use them all. Return the longest row with no three equal neighbours. To make the answer unique, always take the kind with the most flowers left, unless placing it would make three in a row, in which case take the next best; on equal counts take `a` before `b` before `c`.
""", constraints=["0 <= a, b, c <= 100"],
 hints=["Which kind is most at risk of being left over at the end?",
        "What should you check before placing the kind you have most of?",
        "When is it time to stop, even with flowers still in the bucket?"],
 trigger="“No three equal in a row” → take the commonest, falling back to the next when it would make a triple.",
 examples=[([1, 1, 7], "ccaccbcc", "The c's have to be broken up by the single a and b, and one c is left over."),
           ([7, 1, 0], "aabaa", "Only the b can separate the a's, so the row stops at five."),
           ([1, 1, 1], "abc", "All three are tied, so they go in alphabetical order.")],
 tests=[[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0], [0, 0, 100], [100, 100, 100]],
 gen=[{"seed": 1801, "count": 1, "args": [I(0, 100), I(0, 100), I(0, 100)]},
      {"seed": 1802, "count": 1, "args": [K(100), K(100), K(100)]},
      {"seed": 1803, "count": 1, "args": [K(100), K(1), K(1)]},
      {"seed": 1804, "count": 1, "args": [I(0, 5), I(0, 5), I(0, 100)]}],
 cross=[{"seed": 171, "count": 150, "args": [I(0, 8), I(0, 8), I(0, 8)]},
        {"seed": 172, "count": 100, "args": [I(0, 3), I(0, 3), I(0, 3)]}],
 ref="""
    public String longestHappy(int a, int b, int c) {
        // most left first, and on a tie the earlier kind
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[1] != q[1] ? q[1] - p[1] : p[0] - q[0]);
        if (a > 0) heap.add(new int[]{0, a});
        if (b > 0) heap.add(new int[]{1, b});
        if (c > 0) heap.add(new int[]{2, c});
        StringBuilder out = new StringBuilder();
        while (!heap.isEmpty()) {
            int[] best = heap.poll();
            if (!wouldTriple(out, best[0])) {
                out.append((char) ('a' + best[0]));
                if (--best[1] > 0) heap.add(best);
                continue;
            }
            if (heap.isEmpty()) break;                           // nothing else can follow, so the row ends
            int[] second = heap.poll();
            out.append((char) ('a' + second[0]));
            if (--second[1] > 0) heap.add(second);
            heap.add(best);
        }
        return out.toString();
    }

    private boolean wouldTriple(StringBuilder out, int kind) {
        int len = out.length();
        return len >= 2 && out.charAt(len - 1) == (char) ('a' + kind) && out.charAt(len - 2) == (char) ('a' + kind);
    }""",
 brute="""
    public String longestHappy(int a, int b, int c) {
        int[] left = {a, b, c};
        StringBuilder out = new StringBuilder();
        while (true) {
            int pick = -1;                                       // check all three kinds at every position
            for (int kind = 0; kind < 3; kind++) {
                if (left[kind] == 0) continue;
                int len = out.length();
                if (len >= 2 && out.charAt(len - 1) == (char) ('a' + kind)
                             && out.charAt(len - 2) == (char) ('a' + kind)) continue;
                if (pick < 0 || left[kind] > left[pick]) pick = kind;
            }
            if (pick < 0) return out.toString();
            out.append((char) ('a' + pick));
            left[pick]--;
        }
    }""")

prob(slug="rope-join-cost", stage=1, title="Cheapest Way to Join the Ropes", difficulty="Medium",
 whats="Always join the two shortest pieces, and put the join back in with the rest.",
 f=fn("minJoinCost", "long", ("int[]", "ropes")),
 statement="""
A rigger has to splice many lengths of rope into one. Splicing two pieces costs the sum of their lengths, and the spliced piece can be spliced again.

Return the smallest total cost of joining every piece into one. A single piece costs nothing.
""", constraints=["1 <= ropes.length <= 10^5", "1 <= ropes[i] <= 10^4",
                  "the total cost can exceed what an int holds"],
 hints=["Every splice pays for both pieces. A piece spliced early is therefore paid for how many times?",
        "So which two pieces should you splice first?",
        "The piece you create has to take part in later splices too. Where does it belong?"],
 trigger="“Repeatedly combine two items, paying their sum” → a min-heap, joining the two smallest.",
 examples=[([[8, 4, 6, 12]], 58, "4 + 6 costs 10, then 8 + 10 costs 18, then 12 + 18 costs 30."),
           ([[5]], 0, "Nothing to join."),
           ([[1, 2, 3]], 9, "1 + 2 costs 3, then 3 + 3 costs 6.")],
 tests=[[[1]], [[1, 1]], [[10000, 10000]], [[1, 1, 1, 1]], [[1, 10000]], [[2, 3, 5, 7, 11]]],
 gen=[{"seed": 1901, "count": 1, "args": [arr(100000, 1, 10000)]},
      {"seed": 1902, "count": 1, "args": [arr(100000, 10000, 10000)]},
      {"seed": 1903, "count": 1, "args": [arr(100000, 1, 2)]},
      {"seed": 1904, "count": 1, "args": [arr(99999, 1, 10000)]}],
 cross=[{"seed": 181, "count": 150, "args": [arrr(1, 8, 1, 50)]},
        {"seed": 182, "count": 100, "args": [arrr(1, 5, 1, 9)]}],
 ref="""
    public long minJoinCost(int[] ropes) {
        PriorityQueue<Long> heap = new PriorityQueue<>();
        for (int length : ropes) heap.add((long) length);
        long total = 0;
        while (heap.size() > 1) {
            long joined = heap.poll() + heap.poll();
            total += joined;
            heap.add(joined);                                    // the new piece can be joined again
        }
        return total;
    }""",
 brute="""
    public long minJoinCost(int[] ropes) {
        List<Long> pieces = new ArrayList<>();
        for (int length : ropes) pieces.add((long) length);
        long total = 0;
        while (pieces.size() > 1) {
            int first = 0;                                       // hunt for the two shortest by hand each time
            for (int i = 1; i < pieces.size(); i++) if (pieces.get(i) < pieces.get(first)) first = i;
            long shortest = pieces.remove(first);
            int second = 0;
            for (int i = 1; i < pieces.size(); i++) if (pieces.get(i) < pieces.get(second)) second = i;
            long joined = shortest + pieces.remove(second);
            total += joined;
            pieces.add(joined);
        }
        return total;
    }""")

# ============================== Stage 3: two heaps / k-way ==============================
prob(slug="running-median", stage=2, title="Median of a Stream", difficulty="Hard",
 whats="Two heaps: a max-heap for the lower half and a min-heap for the upper half, kept within one of each other.",
 d=design("MedianFinder", [], [("addNum", "void", [("int", "num")]), ("findMedian", "double", [])]),
 compare="FLOAT",
 statement="""
A monitoring dashboard shows the median response time over everything measured so far, updated as each new measurement arrives.

Implement the class: `addNum` records a measurement and `findMedian` returns the median of everything recorded — the middle value when there is an odd number of them, and the mean of the two middle values when there is an even number. `findMedian` is only ever called after at least one `addNum`.
""", constraints=["at most 10^5 calls in total", "-10^5 <= num <= 10^5",
                  "findMedian is only called once at least one number has been added",
                  "an answer within 10^-5 of the correct median is accepted"],
 hints=["Sorting everything on every question works. Which part of the order do you actually need?",
        "If you could always see the largest of the smaller half and the smallest of the larger half, could you answer?",
        "What has to be true about the two halves' sizes, and how do you restore it after an insert?"],
 trigger="“Median / middle of a growing stream” → one heap for each half, kept balanced.",
 examples=[([[["MedianFinder", []], ["addNum", [3]], ["findMedian", []], ["addNum", [7]], ["findMedian", []],
              ["addNum", [5]], ["findMedian", []]]],
            [None, None, 3.0, None, 5.0, None, 5.0],
            "One measurement is its own median; with 3 and 7 the median is their mean; with 3, 5 and 7 it is the 5."),
           ([[["MedianFinder", []], ["addNum", [-2]], ["addNum", [-4]], ["findMedian", []]]],
            [None, None, None, -3.0], "The mean of the two middle values may be negative, and need not be whole."),
           ([[["MedianFinder", []], ["addNum", [8]], ["findMedian", []]]], [None, None, 8.0], "")],
 tests=[[[["MedianFinder", []], ["addNum", [0]], ["findMedian", []]]],
        [[["MedianFinder", []], ["addNum", [5]], ["addNum", [5]], ["findMedian", []]]],
        [[["MedianFinder", []], ["addNum", [100000]], ["addNum", [-100000]], ["findMedian", []]]],
        [[["MedianFinder", []], ["addNum", [1]], ["addNum", [2]], ["addNum", [3]], ["addNum", [4]], ["findMedian", []]]],
        [[["MedianFinder", []], ["addNum", [4]], ["findMedian", []], ["addNum", [3]], ["findMedian", []],
          ["addNum", [2]], ["findMedian", []], ["addNum", [1]], ["findMedian", []]]]],
 gen=[{"seed": 2001, "count": 1, "args": [ops(100000, "MedianFinder",
        [{"name": "addNum", "weight": 2, "args": [I(-100000, 100000)], "sizeDelta": 1},
         {"name": "findMedian", "weight": 1, "needsSize": 1}])]},
      {"seed": 2002, "count": 1, "args": [ops(100000, "MedianFinder",
        [{"name": "addNum", "weight": 1, "args": [I(-5, 5)], "sizeDelta": 1},
         {"name": "findMedian", "weight": 1, "needsSize": 1}])]}],
 cross=[{"seed": 191, "count": 150, "args": [ops(12, "MedianFinder",
        [{"name": "addNum", "weight": 2, "args": [I(-9, 9)], "sizeDelta": 1},
         {"name": "findMedian", "weight": 2, "needsSize": 1}])]},
        {"seed": 192, "count": 100, "args": [ops(6, "MedianFinder",
        [{"name": "addNum", "weight": 1, "args": [I(-3, 3)], "sizeDelta": 1},
         {"name": "findMedian", "weight": 2, "needsSize": 1}])]}],
 ref="""
class MedianFinder {
    private final PriorityQueue<Integer> lower = new PriorityQueue<>(Comparator.reverseOrder());
    private final PriorityQueue<Integer> upper = new PriorityQueue<>();

    public MedianFinder() { }

    public void addNum(int num) {
        lower.add(num);
        upper.add(lower.poll());                                 // the new biggest of the lower half moves across
        if (upper.size() > lower.size()) lower.add(upper.poll());
    }

    public double findMedian() {
        if (lower.size() > upper.size()) return lower.peek();
        return (lower.peek() + (double) upper.peek()) / 2;
    }
}""",
 brute="""
class MedianFinder {
    private final List<Integer> seen = new ArrayList<>();

    public MedianFinder() { }

    public void addNum(int num) {
        seen.add(num);
    }

    public double findMedian() {
        List<Integer> sorted = new ArrayList<>(seen);            // sort the whole history, every single question
        Collections.sort(sorted);
        int n = sorted.size();
        if (n % 2 == 1) return sorted.get(n / 2);
        return (sorted.get(n / 2 - 1) + (double) sorted.get(n / 2)) / 2;
    }
}""")

prob(slug="k-smallest-pair-sums", stage=2, title="The k Smallest Pair Sums", difficulty="Medium",
 whats="Only n of the n·m pairs can be next: start with each a paired to b's front, and step that b along when a pair is taken.",
 f=fn("kSmallestPairs", "List<List<Integer>>", ("int[]", "a"), ("int[]", "b"), ("int", "k")),
 statement="""
A travel site pairs one outbound flight with one return flight, each list already sorted by price, and shows the `k` cheapest combinations.

Return the `k` pairs with the smallest sums as `[value from a, value from b]`. To make the answer unique, order them by sum ascending, then by the position in `a` ascending, then by the position in `b` ascending. Both lists are sorted ascending, and `k` never exceeds the number of pairs.
""", constraints=["1 <= a.length, b.length <= 10^5", "-10^9 <= a[i], b[i] <= 10^9",
                  "a and b are sorted in non-decreasing order",
                  "1 <= k <= 10^4 and k <= a.length * b.length"],
 hints=["There can be ten billion pairs. How many of them could possibly be the very cheapest?",
        "Once you have taken the pair (i, j), which pair becomes a candidate that was not one before?",
        "What should the collection of candidates be, so the cheapest is always to hand?"],
 trigger="“k smallest combinations of two sorted lists” → a heap of candidates, each taken pair pushing its successor.",
 examples=[([[2, 5], [1, 3, 9], 4], [[2, 1], [2, 3], [5, 1], [5, 3]],
            "The sums are 3, 5, 6 and 8; the pair (2,9) at 11 is dearer than all of them."),
           ([[1, 3], [1, 3], 3], [[1, 1], [1, 3], [3, 1]],
            "Two pairs tie at a sum of 4, so the one from the earlier position in a comes first."),
           ([[5], [5], 1], [[5, 5]], "")],
 tests=[[[1], [1], 1], [[1, 2], [3], 2], [[0], [-1, 1], 2], [[-1000000000], [-1000000000], 1],
        [[1, 1, 1], [1, 1], 6], [[1, 2, 3], [4, 5, 6], 5]],
 gen=[{"seed": 2101, "count": 1, "args": [arr(100000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000, sorted=True), K(10000)]},
      {"seed": 2102, "count": 1, "args": [arr(100000, 1, 5, sorted=True), arr(100000, 1, 5, sorted=True), K(10000)]},
      {"seed": 2103, "count": 1, "args": [arr(100000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000, sorted=True), K(1)]},
      {"seed": 2104, "count": 1, "args": [arr(1, 1, 9), arr(100000, 1, 1000, sorted=True), K(10000)]}],
 # fixed lengths here, so that k <= a.length * b.length really holds for every drawn k
 cross=[{"seed": 201, "count": 90, "args": [arr(3, -9, 9, sorted=True), arr(4, -9, 9, sorted=True), I(1, 12)]},
        {"seed": 202, "count": 70, "args": [arr(2, 1, 3, sorted=True), arr(2, 1, 3, sorted=True), I(1, 4)]},
        {"seed": 203, "count": 50, "args": [arr(1, 1, 5), arr(5, 1, 5, sorted=True), I(1, 5)]},
        {"seed": 204, "count": 40, "args": [arr(4, -5, 5, sorted=True), arr(1, -5, 5), I(1, 4)]}],
 ref="""
    public List<List<Integer>> kSmallestPairs(int[] a, int[] b, int k) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> {
            long sp = (long) a[p[0]] + b[p[1]], sq = (long) a[q[0]] + b[q[1]];
            if (sp != sq) return Long.compare(sp, sq);
            if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
            return Integer.compare(p[1], q[1]);
        });
        for (int i = 0; i < a.length && i < k; i++) heap.add(new int[]{i, 0});   // past k, no a can start a pair
        List<List<Integer>> out = new ArrayList<>();
        while (out.size() < k && !heap.isEmpty()) {
            int[] at = heap.poll();
            out.add(List.of(a[at[0]], b[at[1]]));
            if (at[1] + 1 < b.length) heap.add(new int[]{at[0], at[1] + 1});
        }
        return out;
    }""",
 brute="""
    public List<List<Integer>> kSmallestPairs(int[] a, int[] b, int k) {
        List<int[]> best = new ArrayList<>();                    // every pair considered, the k best kept in order
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < b.length; j++) {
                int at = 0;
                while (at < best.size() && !before(a, b, i, j, best.get(at))) at++;
                if (at >= k) continue;
                best.add(at, new int[]{i, j});
                if (best.size() > k) best.remove(best.size() - 1);
            }
        List<List<Integer>> out = new ArrayList<>();
        for (int[] pair : best) out.add(List.of(a[pair[0]], b[pair[1]]));
        return out;
    }

    /** Does the pair (i, j) come before pair q under (sum, position in a, position in b)? */
    private boolean before(int[] a, int[] b, int i, int j, int[] q) {
        long mine = (long) a[i] + b[j], theirs = (long) a[q[0]] + b[q[1]];
        if (mine != theirs) return mine < theirs;
        if (i != q[0]) return i < q[0];
        return j < q[1];
    }""")

prob(slug="merge-k-arrays", stage=2, title="Merge Many Sorted Lists", difficulty="Medium",
 whats="A heap holding the current front of each list, so each value costs log k rather than k.",
 f=fn("mergeKArrays", "int[]", ("int[][]", "arrays")),
 statement="""
A search service collects already-sorted result pages from thousands of shards and has to present one sorted list.

Return every value from every list in one non-decreasing array. Some lists may be empty, and so may `arrays` itself. There can be 10^4 lists, so folding them together one after another is too slow.
""", constraints=["0 <= arrays.length <= 10^4", "the lists hold at most 2 * 10^5 values in total",
                  "each list is sorted in non-decreasing order", "-10^9 <= values <= 10^9"],
 hints=["The next value of the answer is the front of one of the lists. How many candidates is that?",
        "After taking one, how does the set of candidates change?",
        "Merging two lists at a time is easy — what does it cost you when there are ten thousand of them?"],
 trigger="“Merge k sorted things” → a heap of the k fronts.",
 examples=[([[[1, 4], [2, 3], [5]]], [1, 2, 3, 4, 5], "The three fronts 1, 2 and 5 compete; the 1 goes first."),
           ([[[], [7]]], [7], "An empty list contributes nothing."),
           ([[]], [], "No lists at all.")],
 tests=[[[[]]], [[[], []]], [[[1]]], [[[2, 2], [2]]], [[[-1000000000], [1000000000]]], [[[1, 3, 5], [2, 4, 6], []]]],
 gen=[{"seed": 2201, "count": 1, "args": [grid(10000, 20, -1000000000, 1000000000)]},
      {"seed": 2202, "count": 1, "args": [matrix(10000, 1, -1000000000, 1000000000)]},
      {"seed": 2203, "count": 1, "args": [grid(10000, 20, 1, 5)]},
      {"seed": 2204, "count": 1, "args": [grid(100, 2000, -1000000000, 1000000000)]}],
 cross=[{"seed": 211, "count": 150, "args": [grid(4, 3, -9, 9)]},
        {"seed": 212, "count": 100, "args": [matrix(5, 1, -5, 5)]}],
 ref="""
    public int[] mergeKArrays(int[][] arrays) {
        PriorityQueue<int[]> fronts = new PriorityQueue<>((p, q) ->
                Integer.compare(arrays[p[0]][p[1]], arrays[q[0]][q[1]]));
        int total = 0;
        for (int i = 0; i < arrays.length; i++) {
            total += arrays[i].length;
            if (arrays[i].length > 0) fronts.add(new int[]{i, 0});
        }
        int[] out = new int[total];
        int placed = 0;
        while (!fronts.isEmpty()) {
            int[] at = fronts.poll();
            out[placed++] = arrays[at[0]][at[1]];
            if (at[1] + 1 < arrays[at[0]].length) fronts.add(new int[]{at[0], at[1] + 1});
        }
        return out;
    }""",
 brute="""
    public int[] mergeKArrays(int[][] arrays) {
        int[] merged = new int[0];
        for (int[] list : arrays) merged = merge(merged, list);  // walks everything merged so far, every time
        return merged;
    }

    private int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, at = 0;
        while (i < a.length && j < b.length) out[at++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.length) out[at++] = a[i++];
        while (j < b.length) out[at++] = b[j++];
        return out;
    }""")

prob(slug="smallest-covering-range", stage=2, title="The Tightest Covering Range", difficulty="Hard",
 whats="One pointer per list in a min-heap plus the largest value in play: the window is [heap top, that largest].",
 f=fn("smallestRange", "int[]", ("int[][]", "lists")),
 statement="""
Several sensors each report a sorted list of times at which they fired. An inspector needs the shortest time window that contains at least one reading from every sensor.

Return that window as `[start, end]`. To make the answer unique, among windows of equal width return the one with the smaller start. Every list is sorted ascending and non-empty.
""", constraints=["1 <= lists.length <= 10^4", "each list holds at least one value",
                  "the lists hold at most 2 * 10^5 values in total",
                  "each list is sorted in non-decreasing order", "-10^9 <= values <= 10^9"],
 hints=["A window has to contain a value from each list. Given its start, what is the best possible end?",
        "If you hold one value from every list, what are the ends of the window they form?",
        "To make the window tighter you must move one of the values. Which one, and why is there no choice?"],
 trigger="“Smallest window covering one item from each list” → a heap of one pointer per list, advancing the smallest.",
 examples=[([[[2, 5], [1, 4]]], [1, 2], "[1,2] and [4,5] are both one wide, and the tie goes to the smaller start."),
           ([[[1, 5, 9], [4, 6, 8], [2, 3, 7]]], [3, 5], "3 from the third sensor, 4 from the second and 5 from the first."),
           ([[[5]]], [5, 5], "One sensor, one reading.")],
 tests=[[[[1]]], [[[1], [1]]], [[[1], [2]]], [[[1, 2, 3], [3]]], [[[-1000000000], [1000000000]]],
        [[[1, 1], [1, 1], [1, 1]]]],
 gen=[{"seed": 2301, "count": 1, "args": [grid(10000, 20, -1000000000, 1000000000)]},
      {"seed": 2302, "count": 1, "args": [grid(10000, 20, 1, 50)]},
      {"seed": 2303, "count": 1, "args": [matrix(10000, 1, 1, 1000000)]},
      {"seed": 2304, "count": 1, "args": [grid(100, 2000, -1000000000, 1000000000)]}],
 cross=[{"seed": 221, "count": 150, "args": [grid(4, 3, 1, 20)]},
        {"seed": 222, "count": 100, "args": [matrix(4, 1, 1, 9)]}],
 ref="""
    public int[] smallestRange(int[][] lists) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) ->
                Integer.compare(lists[p[0]][p[1]], lists[q[0]][q[1]]));
        long largest = Long.MIN_VALUE;
        for (int i = 0; i < lists.length; i++) {
            heap.add(new int[]{i, 0});
            largest = Math.max(largest, lists[i][0]);
        }
        int[] best = null;
        while (true) {
            int[] at = heap.poll();
            long smallest = lists[at[0]][at[1]];
            // the window only ever starts later from here on, so the first of an equal width is the one to keep
            if (best == null || largest - smallest < (long) best[1] - best[0]) best = new int[]{(int) smallest, (int) largest};
            if (at[1] + 1 == lists[at[0]].length) return best;   // that sensor is used up: no window can follow
            at[1]++;
            largest = Math.max(largest, lists[at[0]][at[1]]);
            heap.add(at);
        }
    }""",
 brute="""
    public int[] smallestRange(int[][] lists) {
        int[] best = null;
        for (int[] list : lists)                                 // try every reading as the start of the window
            for (int start : list) {
                long end = Long.MIN_VALUE;
                boolean covers = true;
                for (int[] other : lists) {
                    long nearest = Long.MAX_VALUE;               // and search every list for its first reading at or after it
                    for (int value : other) if (value >= start && value < nearest) nearest = value;
                    if (nearest == Long.MAX_VALUE) {
                        covers = false;
                        break;
                    }
                    end = Math.max(end, nearest);
                }
                if (!covers) continue;
                long width = end - start;
                if (best == null || width < (long) best[1] - best[0]
                        || (width == (long) best[1] - best[0] && start < best[0]))
                    best = new int[]{start, (int) end};
            }
        return best;
    }""")

# ============================== Stage 4: sort by time + heap ==============================
prob(slug="cpu-order", stage=3, title="Which Job Runs Next", difficulty="Medium",
 whats="Sort by arrival, let everything that has arrived wait in a heap, and jump the clock forward when nothing has.",
 f=fn("cpuOrder", "int[]", ("int[][]", "tasks")),
 statement="""
A single processor takes jobs as they arrive. Whenever it is free it starts the shortest job that has already arrived, runs it to completion without interruption, and if nothing has arrived it waits for the next one.

`tasks[i]` is `[arrival, duration]`. Return the positions of the jobs in the order they are started. To make the answer unique, when several waiting jobs have the same duration the one with the smaller position starts first.
""", constraints=["1 <= tasks.length <= 10^5", "1 <= arrival, duration <= 10^9",
                  "the clock can run past what an int holds"],
 hints=["At the moment the processor frees up, which jobs are candidates?",
        "That set grows as the clock advances. What structure gives you the shortest of it cheaply?",
        "What should happen when the processor is free but nothing has arrived yet?"],
 trigger="“Serve whatever has arrived, best first” → sort by arrival time and keep the arrivals in a heap.",
 examples=[([[[1, 2], [2, 4], [3, 1]]], [0, 2, 1],
            "Job 0 runs from minute 1 to 3; by then jobs 1 and 2 have arrived and job 2 is the shorter."),
           ([[[1, 3], [1, 3]]], [0, 1], "Same arrival and same duration, so the earlier position goes first."),
           ([[[5, 1]]], [0], "")],
 tests=[[[[1, 1]]], [[[1, 1], [1, 1]]], [[[1, 5], [2, 1]]], [[[10, 1], [1, 10]]],
        [[[1, 1000000000], [2, 1], [3, 1]]], [[[1, 2], [100, 1]]]],
 gen=[{"seed": 2401, "count": 1, "args": [matrix(100000, 2, 1, 1000000000)]},
      {"seed": 2402, "count": 1, "args": [matrix(100000, 2, 1, 5)]},
      {"seed": 2403, "count": 1, "args": [matrix(100000, 2, 1, 100)]},
      {"seed": 2404, "count": 1, "args": [matrix(99999, 2, 1, 1000000000)]}],
 cross=[{"seed": 231, "count": 150, "args": [matrix(8, 2, 1, 9)]},
        {"seed": 232, "count": 100, "args": [matrix(4, 2, 1, 4)]}],
 ref="""
    public int[] cpuOrder(int[][] tasks) {
        int[][] byArrival = new int[tasks.length][];             // {arrival, duration, position}
        for (int i = 0; i < tasks.length; i++) byArrival[i] = new int[]{tasks[i][0], tasks[i][1], i};
        Arrays.sort(byArrival, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<int[]> waiting = new PriorityQueue<>((p, q) ->
                p[1] != q[1] ? Integer.compare(p[1], q[1]) : Integer.compare(p[2], q[2]));
        int[] out = new int[tasks.length];
        long now = 0;
        int next = 0, started = 0;
        while (started < tasks.length) {
            while (next < tasks.length && byArrival[next][0] <= now) waiting.add(byArrival[next++]);
            if (waiting.isEmpty()) {
                now = byArrival[next][0];                        // idle: jump to the next arrival
                continue;
            }
            int[] pick = waiting.poll();
            out[started++] = pick[2];
            now += pick[1];
        }
        return out;
    }""",
 brute="""
    public int[] cpuOrder(int[][] tasks) {
        boolean[] started = new boolean[tasks.length];
        int[] out = new int[tasks.length];
        long now = 0;
        for (int placed = 0; placed < tasks.length; ) {
            int pick = -1;                                       // look through every job at every decision
            for (int i = 0; i < tasks.length; i++) {
                if (started[i] || tasks[i][0] > now) continue;
                if (pick < 0 || tasks[i][1] < tasks[pick][1]) pick = i;
            }
            if (pick < 0) {
                long soonest = Long.MAX_VALUE;
                for (int i = 0; i < tasks.length; i++) if (!started[i]) soonest = Math.min(soonest, tasks[i][0]);
                now = soonest;
                continue;
            }
            started[pick] = true;
            out[placed++] = pick;
            now += tasks[pick][1];
        }
        return out;
    }""")

prob(slug="busiest-room", stage=3, title="The Busiest Room", difficulty="Hard",
 whats="Two heaps: free rooms by number and busy rooms by when they free up, with a delayed booking keeping its length.",
 f=fn("busiestRoom", "int", ("int", "n"), ("int[][]", "meetings")),
 statement="""
A building has `n` meeting rooms numbered from 0. Bookings are taken in order of start time; each one goes into the lowest-numbered room that is free at that moment. If every room is busy, the booking waits for the first room to free up and then runs for its full original length, delayed.

`meetings[i]` is `[start, end]` and all the start times are different. Return the room that holds the most bookings; to make the answer unique, return the smallest such room number.
""", constraints=["1 <= n <= 10^5", "1 <= meetings.length <= 10^5",
                  "1 <= start < end <= 2 * 10^9", "the start times are all different",
                  "end times can run past what an int holds once bookings are delayed"],
 hints=["Bookings have to be handled in start order. What do you need to know at each one?",
        "Two different questions come up: which rooms are free, and which frees up soonest. Can one structure answer both well?",
        "A delayed booking does not get shortened. What exactly does it occupy, and until when?"],
 trigger="“Assign arrivals to the first free server” → a heap of free ones and a heap of busy ones by release time.",
 examples=[([2, [[1, 10], [2, 7], [3, 4]]], 1,
            "Rooms 0 and 1 take the first two bookings; the third waits for room 1 to free at 7 and still runs its full minute, so room 1 holds two."),
           ([1, [[1, 2], [3, 4]]], 0, "One room takes everything."),
           ([3, [[5, 6], [1, 2]]], 0, "Both bookings fit in room 0, since the earlier one has ended by the time the later starts.")],
 tests=[[1, [[1, 2]]], [2, [[1, 2]]], [2, [[1, 5], [2, 3]]], [1, [[1, 100], [2, 3], [4, 5]]],
        [3, [[1, 20], [2, 10], [3, 5], [4, 6]]], [2, [[1, 1000000000], [2, 3]]]],
 gen=[{"seed": 2501, "count": 1, "args": [K(100000), meetings(100000, 1, 1000000000, 1000000000)]},
      {"seed": 2502, "count": 1, "args": [K(100000), meetings(100000, 5, 1, 10)]},
      {"seed": 2503, "count": 1, "args": [K(50), meetings(100000, 1, 1000, 10000)]},
      {"seed": 2504, "count": 1, "args": [K(100000), meetings(100000, 3, 100, 1000000)]}],
 cross=[{"seed": 241, "count": 150, "args": [I(1, 4), meetings(8, 3, 1, 9)]},
        {"seed": 242, "count": 100, "args": [I(1, 2), meetings(5, 2, 2, 6)]}],
 ref="""
    public int busiestRoom(int n, int[][] meetings) {
        int[][] byStart = meetings.clone();
        Arrays.sort(byStart, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<Integer> free = new PriorityQueue<>();
        for (int room = 0; room < n; room++) free.add(room);
        PriorityQueue<long[]> busy = new PriorityQueue<>((p, q) ->
                p[0] != q[0] ? Long.compare(p[0], q[0]) : Long.compare(p[1], q[1]));
        int[] held = new int[n];
        for (int[] booking : byStart) {
            long start = booking[0], end = booking[1];
            while (!busy.isEmpty() && busy.peek()[0] <= start) free.add((int) busy.poll()[1]);
            int room;
            if (!free.isEmpty()) {
                room = free.poll();
                busy.add(new long[]{end, room});
            } else {
                long[] soonest = busy.poll();                    // wait, then run the full length anyway
                room = (int) soonest[1];
                busy.add(new long[]{soonest[0] + (end - start), room});
            }
            held[room]++;
        }
        int best = 0;
        for (int room = 1; room < n; room++) if (held[room] > held[best]) best = room;
        return best;
    }""",
 brute="""
    public int busiestRoom(int n, int[][] meetings) {
        int[][] byStart = meetings.clone();
        Arrays.sort(byStart, (p, q) -> Integer.compare(p[0], q[0]));
        long[] freeFrom = new long[n];
        int[] held = new int[n];
        for (int[] booking : byStart) {
            int pick = -1;                                       // walk all n rooms for every booking
            for (int room = 0; room < n; room++) if (freeFrom[room] <= booking[0] && pick < 0) pick = room;
            if (pick >= 0) {
                freeFrom[pick] = booking[1];
            } else {
                for (int room = 0; room < n; room++) if (pick < 0 || freeFrom[room] < freeFrom[pick]) pick = room;
                freeFrom[pick] += booking[1] - booking[0];
            }
            held[pick]++;
        }
        int best = 0;
        for (int room = 1; room < n; room++) if (held[room] > held[best]) best = room;
        return best;
    }""")

prob(slug="bricks-and-ladders", stage=3, title="Bricks or a Ladder", difficulty="Medium",
 whats="Spend ladders on the biggest climbs by keeping the laddered climbs in a min-heap and paying the smallest with bricks.",
 f=fn("furthestBuilding", "int", ("int[]", "heights"), ("int", "bricks"), ("int", "ladders")),
 statement="""
A window cleaner moves along a row of buildings. Going to a building that is no taller costs nothing; going to a taller one costs either as many bricks as the difference in height, or one ladder whatever the difference.

Starting at the first building, return the index of the furthest building that can be reached.
""", constraints=["1 <= heights.length <= 10^5", "1 <= heights[i] <= 10^9",
                  "0 <= bricks <= 10^9", "0 <= ladders <= heights.length"],
 hints=["Ladders do not care how big a climb is. Which climbs are they worth saving for?",
        "You only learn a climb is small once you have met a bigger one later. Can a decision be changed afterwards?",
        "If you have used all the ladders and meet a bigger climb, which of your laddered climbs should be paid for with bricks instead?"],
 trigger="“Spend a limited number of free passes on the biggest costs” → heap the passes used and swap the smallest out.",
 examples=[([[1, 5, 1, 2, 3], 4, 0], 2,
            "The climb of 4 uses all the bricks; the next climb of 1 cannot be paid for, so building 2 is the furthest."),
           ([[6, 6, 6], 0, 0], 2, "Nothing goes up, so no bricks or ladders are needed."),
           ([[1, 10], 0, 1], 1, "The single ladder covers the climb of 9 whatever its size.")],
 tests=[[[1], 0, 0], [[1, 2], 0, 0], [[1, 2], 1, 0], [[5, 1], 0, 0], [[1, 3, 5, 7], 2, 1], [[2, 2, 2, 2], 0, 0]],
 gen=[{"seed": 2601, "count": 1, "args": [arr(100000, 1, 1000000000), I(0, 1000000000), I(0, 100)]},
      {"seed": 2602, "count": 1, "args": [arr(100000, 1, 1000000000), K(1000000000), K(0)]},
      {"seed": 2603, "count": 1, "args": [arr(100000, 1, 100), I(0, 1000), I(0, 50)]},
      {"seed": 2604, "count": 1, "args": [arr(100000, 1, 1000000000), K(0), K(100000)]}],
 cross=[{"seed": 251, "count": 150, "args": [arrr(1, 8, 1, 20), I(0, 15), I(0, 3)]},
        {"seed": 252, "count": 100, "args": [arrr(1, 6, 1, 9), I(0, 8), I(0, 2)]}],
 ref="""
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> laddered = new PriorityQueue<>();  // the climbs ladders are on, smallest on top
        long left = bricks;
        for (int i = 0; i + 1 < heights.length; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            laddered.add(climb);
            if (laddered.size() > ladders) {
                left -= laddered.poll();                          // the smallest laddered climb takes bricks instead
                if (left < 0) return i;
            }
        }
        return heights.length - 1;
    }""",
 brute="""
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        int best = 0;
        for (int reach = 1; reach < heights.length; reach++) {    // re-examine the whole route for every building
            List<Integer> climbs = new ArrayList<>();
            for (int i = 0; i < reach; i++) {
                int climb = heights[i + 1] - heights[i];
                if (climb > 0) climbs.add(climb);
            }
            climbs.sort(Comparator.reverseOrder());               // ladders go on the biggest climbs
            long needed = 0;
            for (int i = ladders; i < climbs.size(); i++) needed += climbs.get(i);
            if (needed <= bricks) best = reach;
        }
        return best;
    }""")

prob(slug="refuel-stops", stage=3, title="Fewest Refuelling Stops", difficulty="Hard",
 whats="Drive past the stations remembering their fuel in a max-heap, and only refuel — from the biggest — when you would otherwise stop.",
 f=fn("minRefuelStops", "int", ("int", "target"), ("int", "startFuel"), ("int[][]", "stations")),
 statement="""
A lorry drives `target` miles with `startFuel` miles of fuel in the tank, passing filling stations on the way. Filling up at a station adds all of that station's fuel to the tank, and the tank has no limit.

`stations[i]` is `[position, fuel]`, given in any order. Return the fewest stops needed to reach the target, or `-1` if it cannot be reached.
""", constraints=["1 <= target <= 10^9", "0 <= startFuel <= 10^9",
                  "0 <= stations.length <= 10^5", "1 <= position < target", "1 <= fuel <= 10^9",
                  "total fuel can exceed what an int holds"],
 hints=["You never have to decide at a station whether to fill up there and then. Why not?",
        "Suppose you are about to run out. Of all the stations you have driven past, which one do you wish you had used?",
        "So what should you be carrying as you drive, and when do you reach into it?"],
 trigger="“Fewest top-ups to get somewhere” → pass everything by, heap what you skipped, take the best only when stuck.",
 examples=[([100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]], 2,
            "Fill up at mile 10 to reach 70, then take the biggest station passed, the 40 at mile 60."),
           ([50, 50, []], 0, "The tank is already enough."),
           ([100, 1, [[50, 50]]], -1, "The lorry cannot even reach the first station.")],
 tests=[[10, 10, []], [10, 9, []], [10, 1, [[1, 9]]], [10, 1, [[1, 1], [2, 1]]],
        [1000000000, 1000000000, []], [100, 10, [[10, 10], [20, 10], [30, 100]]]],
 gen=[{"seed": 2701, "count": 1, "args": [K(1000000000), I(1, 100000), matrix(100000, 2, 1, 999999999)]},
      {"seed": 2702, "count": 1, "args": [K(1000000000), K(1000000), matrix(100000, 2, 1, 1000000)]},
      {"seed": 2703, "count": 1, "args": [K(1000000000), K(1), matrix(100000, 2, 1, 2)]},
      {"seed": 2704, "count": 1, "args": [K(1000000), K(1000), matrix(100000, 2, 1, 999999)]}],
 cross=[{"seed": 261, "count": 150, "args": [I(5, 40), I(0, 20), matrix(6, 2, 1, 15)]},
        {"seed": 262, "count": 100, "args": [I(5, 20), I(0, 10), matrix(3, 2, 1, 9)]}],
 ref="""
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int[][] byPosition = stations.clone();
        Arrays.sort(byPosition, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<Integer> passed = new PriorityQueue<>(Comparator.reverseOrder());
        long reach = startFuel;
        int stops = 0, next = 0;
        while (reach < target) {
            while (next < byPosition.length && byPosition[next][0] <= reach) passed.add(byPosition[next++][1]);
            if (passed.isEmpty()) return -1;                     // stuck, with nothing left to have used
            reach += passed.poll();
            stops++;
        }
        return stops;
    }""",
 brute="""
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int[][] byPosition = stations.clone();
        Arrays.sort(byPosition, (p, q) -> Integer.compare(p[0], q[0]));
        long[] furthest = new long[byPosition.length + 1];       // furthest[s] = how far s stops can get you
        Arrays.fill(furthest, Long.MIN_VALUE);
        furthest[0] = startFuel;
        for (int i = 0; i < byPosition.length; i++)              // every station against every number of stops
            for (int stops = i; stops >= 0; stops--)
                if (furthest[stops] >= byPosition[i][0])
                    furthest[stops + 1] = Math.max(furthest[stops + 1], furthest[stops] + byPosition[i][1]);
        for (int stops = 0; stops < furthest.length; stops++) if (furthest[stops] >= target) return stops;
        return -1;
    }""")

prob(slug="max-capital", stage=3, title="Pick the Best Projects", difficulty="Hard",
 whats="Sort projects by what they cost to start, unlock everything affordable into a max-heap of profits, and take the best.",
 f=fn("maxCapital", "long", ("int", "k"), ("int", "w"), ("int[]", "profits"), ("int[]", "capital")),
 statement="""
A fund starts with `w` of capital and may finance at most `k` projects, one after another. A project can only be financed if the fund's capital is at least that project's requirement, and finishing it adds its profit to the capital. Each project can be financed at most once.

Return the largest capital the fund can end up with.
""", constraints=["1 <= k <= 10^5", "0 <= w <= 10^9",
                  "1 <= profits.length == capital.length <= 10^5",
                  "0 <= profits[i] <= 10^4", "0 <= capital[i] <= 10^9",
                  "the final capital can exceed what an int holds"],
 hints=["At any moment, which projects are available, and what happens to that set as the capital grows?",
        "Among the available ones, which should the fund pick, and does picking it ever make a later pick impossible?",
        "In what order should the projects be considered so that the available set only ever grows?"],
 trigger="“Unlock options as a budget grows, take the best” → sort by requirement, heap the unlocked by value.",
 examples=[([2, 0, [1, 2, 3], [0, 1, 1]], 4,
            "Only the first project is affordable at the start; its profit of 1 unlocks the other two, and the better is 3."),
           ([1, 5, [7], [9]], 5, "Nothing is affordable, so the capital is untouched."),
           ([3, 0, [4], [0]], 4, "There is only one project, so the other two chances go unused.")],
 tests=[[1, 0, [1], [0]], [1, 0, [1], [1]], [2, 0, [1, 1], [0, 0]], [5, 0, [10000], [0]],
        [2, 1000000000, [10000, 10000], [0, 0]], [3, 0, [1, 2, 3], [0, 10, 100]]],
 gen=[{"seed": 2801, "count": 1, "args": [K(100000), I(0, 1000), arr(100000, 0, 10000), arr(100000, 0, 1000000)]},
      {"seed": 2802, "count": 1, "args": [K(100000), K(1000000000), arr(100000, 0, 10000), arr(100000, 0, 1000000000)]},
      {"seed": 2803, "count": 1, "args": [K(50000), K(0), arr(100000, 0, 10000), arr(100000, 0, 10)]},
      {"seed": 2804, "count": 1, "args": [K(100000), K(0), arr(100000, 1, 10000), arr(100000, 0, 0)]}],
 cross=[{"seed": 271, "count": 150, "args": [I(1, 8), I(0, 10), arr(8, 0, 20), arr(8, 0, 25)]},
        {"seed": 272, "count": 100, "args": [I(1, 4), I(0, 5), arr(4, 0, 9), arr(4, 0, 12)]}],
 ref="""
    public long maxCapital(int k, int w, int[] profits, int[] capital) {
        Integer[] byCapital = new Integer[profits.length];
        for (int i = 0; i < byCapital.length; i++) byCapital[i] = i;
        Arrays.sort(byCapital, (p, q) -> Integer.compare(capital[p], capital[q]));
        PriorityQueue<Integer> affordable = new PriorityQueue<>(Comparator.reverseOrder());
        long have = w;
        int next = 0;
        for (int round = 0; round < k; round++) {
            while (next < byCapital.length && capital[byCapital[next]] <= have)
                affordable.add(profits[byCapital[next++]]);       // the set only ever grows
            if (affordable.isEmpty()) break;
            have += affordable.poll();
        }
        return have;
    }""",
 brute="""
    public long maxCapital(int k, int w, int[] profits, int[] capital) {
        boolean[] financed = new boolean[profits.length];
        long have = w;
        for (int round = 0; round < k; round++) {
            int pick = -1;                                        // look through every project in every round
            for (int i = 0; i < profits.length; i++) {
                if (financed[i] || capital[i] > have) continue;
                if (pick < 0 || profits[i] > profits[pick]) pick = i;
            }
            if (pick < 0) break;
            financed[pick] = true;
            have += profits[pick];
        }
        return have;
    }""")

prob(slug="course-deadlines", stage=3, title="How Many Courses Fit", difficulty="Hard",
 whats="Go through the deadlines in order and, whenever the total runs over, drop the longest course taken so far.",
 f=fn("maxCourses", "int", ("int[][]", "courses")),
 statement="""
A student takes online courses one at a time, starting on day 1. `courses[i]` is `[duration, lastDay]`: the course takes that many days of study and must be finished by the end of that day.

Return the largest number of courses that can be completed.
""", constraints=["1 <= courses.length <= 10^5", "1 <= duration <= 10^4", "1 <= lastDay <= 10^4"],
 hints=["In what order is it safe to consider the courses? What would a valid timetable look like if you sorted them?",
        "Suppose you have taken some courses and the next one pushes you past its deadline. Does giving it up help most?",
        "If instead you drop one of the courses already taken, which one buys you the most time, and what does the count do?"],
 trigger="“Fit as many deadline jobs as possible” → sort by deadline and undo the longest when you overrun.",
 examples=[([[[2, 5], [3, 7], [4, 6]]], 2,
            "Taking the 2-day and the 4-day course fills days 1 to 6; all three would need 9 days and miss a deadline."),
           ([[[5, 5]]], 1, "It finishes exactly on its last day."),
           ([[[3, 2]]], 0, "The course is longer than the time it has.")],
 tests=[[[[1, 1]]], [[[2, 1]]], [[[1, 1], [1, 1]]], [[[1, 2], [2, 3]]],
        [[[10000, 10000]]], [[[1, 3], [2, 3], [3, 3]]]],
 gen=[{"seed": 2901, "count": 1, "args": [matrix(100000, 2, 1, 10000)]},
      {"seed": 2902, "count": 1, "args": [matrix(100000, 2, 1, 100)]},
      {"seed": 2903, "count": 1, "args": [matrix(100000, 2, 9000, 10000)]},
      {"seed": 2904, "count": 1, "args": [matrix(99999, 2, 1, 10000)]}],
 cross=[{"seed": 281, "count": 150, "args": [matrix(8, 2, 1, 20)]},
        {"seed": 282, "count": 100, "args": [matrix(5, 2, 1, 9)]}],
 ref="""
    public int maxCourses(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, (p, q) -> Integer.compare(p[1], q[1]));
        PriorityQueue<Integer> taken = new PriorityQueue<>(Comparator.reverseOrder());
        long day = 0;
        for (int[] course : byDeadline) {
            taken.add(course[0]);
            day += course[0];
            if (day > course[1]) day -= taken.poll();            // swap the longest one out; the count is unchanged
        }
        return taken.size();
    }""",
 brute="""
    public int maxCourses(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, (p, q) -> Integer.compare(p[1], q[1]));
        return best(byDeadline, 0, 0);                           // try taking and skipping every course
    }

    private int best(int[][] byDeadline, int at, long day) {
        if (at == byDeadline.length) return 0;
        int skip = best(byDeadline, at + 1, day);
        if (day + byDeadline[at][0] > byDeadline[at][1]) return skip;
        return Math.max(skip, 1 + best(byDeadline, at + 1, day + byDeadline[at][0]));
    }""")

prob(slug="best-subsequence-score", stage=3, title="Best Sum Times Smallest", difficulty="Medium",
 whats="Walk the second list from the biggest down, so the value in hand is the minimum, and keep the k largest first-list values in a min-heap.",
 f=fn("maxScore", "long", ("int[]", "a"), ("int[]", "b"), ("int", "k")),
 statement="""
A team of `k` people is picked from a pool. Each person has an output figure and a reliability figure, and the team's score is the sum of the chosen outputs multiplied by the smallest reliability among them.

Choose exactly `k` positions and return the largest score obtainable. `a` holds the outputs and `b` the reliabilities.
""", constraints=["1 <= k <= a.length <= 10^5", "a.length == b.length",
                  "1 <= a[i], b[i] <= 10^5", "the score can exceed what an int holds"],
 hints=["Whoever has the smallest reliability on the team fixes the multiplier. What is left to decide after that?",
        "If you go through the pool from the most reliable downwards, what can you say about the person you have just reached?",
        "Among everyone at least that reliable, which k outputs do you want, and which one should leave when a better arrives?"],
 trigger="“Maximise a sum times a minimum” → sort by the minimum's field and keep the best k of the other.",
 examples=[([[2, 4, 3], [5, 1, 6], 2], 25,
            "Taking positions 0 and 2 gives outputs 2 + 3 and the smaller reliability 5."),
           ([[9], [3], 1], 27, ""),
           ([[1, 1, 1], [4, 4, 4], 3], 12, "All reliabilities are equal, so the whole pool is taken.")],
 tests=[[[1], [1], 1], [[1, 1], [1, 1], 1], [[1, 2], [2, 1], 2], [[100000], [100000], 1],
        [[1, 2, 3], [3, 2, 1], 2], [[5, 5, 5], [1, 2, 3], 1]],
 gen=[{"seed": 3001, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000), I(1, 100000)]},
      {"seed": 3002, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 7, 7), I(1, 100000)]},
      # a small k still leaves the subset-enumerating brute at n^k, which is hopeless at this size
      {"seed": 3003, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000), K(3)]},
      {"seed": 3004, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000), K(100000)]}],
 cross=[{"seed": 291, "count": 150, "args": [arr(8, 1, 20), arr(8, 1, 20), I(1, 8)]},
        {"seed": 292, "count": 100, "args": [arr(5, 1, 9), arr(5, 1, 9), I(1, 5)]}],
 ref="""
    public long maxScore(int[] a, int[] b, int k) {
        Integer[] byReliability = new Integer[a.length];
        for (int i = 0; i < byReliability.length; i++) byReliability[i] = i;
        Arrays.sort(byReliability, (p, q) -> Integer.compare(b[q], b[p]));   // most reliable first
        PriorityQueue<Integer> chosen = new PriorityQueue<>();               // the k largest outputs so far
        long sum = 0, best = 0;
        for (int i : byReliability) {
            chosen.add(a[i]);
            sum += a[i];
            if (chosen.size() > k) sum -= chosen.poll();
            if (chosen.size() == k) best = Math.max(best, sum * b[i]);       // b[i] is the smallest in hand
        }
        return best;
    }""",
 brute="""
    public long maxScore(int[] a, int[] b, int k) {
        return best(a, b, k, 0, 0, Long.MAX_VALUE, 0);           // try every choice of k positions
    }

    private long best(int[] a, int[] b, int k, int at, long sum, long smallest, int taken) {
        if (taken == k) return sum * smallest;
        if (at == a.length) return 0;
        long skip = best(a, b, k, at + 1, sum, smallest, taken);
        long take = best(a, b, k, at + 1, sum + a[at], Math.min(smallest, b[at]), taken + 1);
        return Math.max(skip, take);
    }""")

prob(slug="hire-workers", stage=3, title="Cheapest Team of k", difficulty="Hard",
 whats="Sort by what each worker charges per unit of work; for each rate, keep the k smallest workloads in a max-heap.",
 f=fn("minHireCost", "double", ("int[]", "quality"), ("int[]", "wage"), ("int", "k")),
 compare="FLOAT",
 statement="""
A workshop hires exactly `k` workers under two rules: every hired worker is paid in proportion to how much work they do, using the same rate for all of them, and nobody is paid less than the minimum they asked for.

Worker `i` does `quality[i]` units of work and will not work for less than `wage[i]`. Return the smallest total pay that satisfies both rules.
""", constraints=["1 <= k <= quality.length <= 10^5", "quality.length == wage.length",
                  "1 <= quality[i], wage[i] <= 10^4",
                  "an answer within 10^-5 of the correct total is accepted"],
 hints=["One shared rate has to satisfy everybody hired. What does each worker demand of that rate?",
        "So, for a team, which worker decides the rate, and what is the total pay in terms of that rate?",
        "If you fix the worker who sets the rate, who else may be hired, and which of them do you want?"],
 trigger="“One shared rate, pick k” → sort by each item's required rate and keep the k cheapest of the rest.",
 examples=[([[10, 20, 5], [70, 50, 30], 2], 105.0,
            "Workers 0 and 2 at the rate 7 per unit cost 70 and 35; any other pair costs more."),
           ([[1], [5], 1], 5.0, "One worker, paid exactly what they asked."),
           ([[2, 2], [4, 4], 2], 8.0, "Both ask the same rate of 2 per unit.")],
 tests=[[[1], [1], 1], [[1, 1], [1, 1], 2], [[1, 2], [2, 1], 1], [[10000], [10000], 1],
        [[3, 1, 2], [9, 1, 4], 2], [[1, 1, 1], [1, 2, 3], 3]],
 gen=[{"seed": 3101, "count": 1, "args": [arr(100000, 1, 10000), arr(100000, 1, 10000), I(1, 100000)]},
      {"seed": 3102, "count": 1, "args": [arr(100000, 1, 1), arr(100000, 1, 10000), I(1, 100000)]},
      {"seed": 3103, "count": 1, "args": [arr(100000, 1, 10000), arr(100000, 1, 10000), K(1)]},
      {"seed": 3104, "count": 1, "args": [arr(100000, 1, 10000), arr(100000, 1, 10000), K(100000)]}],
 cross=[{"seed": 301, "count": 150, "args": [arr(8, 1, 20), arr(8, 1, 20), I(1, 8)]},
        {"seed": 302, "count": 100, "args": [arr(5, 1, 9), arr(5, 1, 9), I(1, 5)]}],
 ref="""
    public double minHireCost(int[] quality, int[] wage, int k) {
        Integer[] byRate = new Integer[quality.length];
        for (int i = 0; i < byRate.length; i++) byRate[i] = i;
        // wage[p] / quality[p] <= wage[q] / quality[q], compared without dividing
        Arrays.sort(byRate, (p, q) -> Long.compare((long) wage[p] * quality[q], (long) wage[q] * quality[p]));
        PriorityQueue<Integer> team = new PriorityQueue<>(Comparator.reverseOrder());
        long work = 0;
        double best = Double.MAX_VALUE;
        for (int i : byRate) {
            team.add(quality[i]);
            work += quality[i];
            if (team.size() > k) work -= team.poll();            // drop the biggest workload
            if (team.size() == k) best = Math.min(best, (double) work * wage[i] / quality[i]);
        }
        return best;
    }""",
 brute="""
    public double minHireCost(int[] quality, int[] wage, int k) {
        double best = Double.MAX_VALUE;
        for (int i = 0; i < quality.length; i++) {               // let every worker in turn set the rate
            List<Integer> willing = new ArrayList<>();
            for (int j = 0; j < quality.length; j++)             // and look through everyone else each time
                if ((long) wage[j] * quality[i] <= (long) wage[i] * quality[j]) willing.add(quality[j]);
            if (willing.size() < k) continue;
            Collections.sort(willing);
            long work = 0;
            for (int t = 0; t < k; t++) work += willing.get(t);
            best = Math.min(best, (double) work * wage[i] / quality[i]);
        }
        return best;
    }""")


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "heap", "stage": p["stage"], "order": i, "title": p["title"],
                "difficulty": p["difficulty"], "whatsNew": p["whats"]}
        if p.get("d"):
            meta["design"] = p["d"]
        else:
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
