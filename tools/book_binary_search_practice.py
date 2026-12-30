"""Practice expansion for the Binary Search problem book: +27 rungs, then the whole book is renumbered.

Run:  python3 tools/book_binary_search_practice.py

The 25 problems the book already had are NOT regenerated - user progress is keyed by slug, so their slug,
statement, solutions and tests must stay exactly as they are. For those this script changes two things only:
the `"order"` line of problem.json (a targeted line rewrite done on BYTES, so the file's CRLF endings and every
other byte survive untouched) and the NN- prefix of the directory.

New rungs are inserted at the positions below and come in four kinds: TWIN (same idea, new disguise), BRIDGE (a
smaller step before a harder rung), NEW (a pattern the book did not have) and REVIEW (stage 5, whose statements
say nothing about which idea applies). Every new whatsNew names the earlier rung it repeats or extends.

Eleven of the new rungs have a brute force that is honestly linear or tiny, so the sweep cannot prove the
intended idea is needed; for those the O(log n) point is carried by whatsNew and the hints instead.
"""
import json, os, re, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "binary-search")

# ---------------------------------------------------------------- the whole book, in final order
BOOK = [
    (0, ["find-many", "find-in-descending", "insert-positions", "floor-and-ceiling", "integer-sqrt",
         "integer-cube-root", "perfect-square", "exact-root"]),
    (1, ["first-and-last", "count-occurrences", "count-between", "closest-values", "next-letter",
         "previous-smaller", "count-negatives-grid", "row-most-ones", "h-index-sorted"]),
    (2, ["mountain-peak", "mountain-search", "rotated-minimum", "rotation-count", "rotated-search-many",
         "rotated-contains-dups", "rotated-min-dups", "single-in-pairs", "missing-from-sorted",
         "kth-missing", "matrix-search-many", "staircase-search"]),
    (3, ["check-first", "eating-speed", "trips-in-time", "smallest-divisor", "ship-capacity",
         "smallest-bag-limit", "bouquet-days", "repair-time", "split-largest-sum", "magnetic-spread",
         "sweetest-share", "battery-runtime", "peak-at-index"]),
    (4, ["count-at-most-grid", "kth-in-sorted-grid", "kth-pair-sum", "kth-pair-distance",
         "kth-of-two-sorted", "median-two-sorted"]),
    (5, ["full-staircase-rows", "special-count", "strong-pairs", "budget-picks"]),
]

NEW = {}

def prob(**k):
    NEW[k["slug"]] = k

def fn(name, returns, *params, out=None):
    f = {"name": name, "returns": returns, "params": [{"name": n, "type": t} for t, n in params]}
    if out is not None:
        f["outputArg"] = out
    return f

def arr(n, lo, hi, **opt):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi, **opt}

def arrr(nmin, nmax, lo, hi, **opt):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, **opt}

def desc(n, lo, hi):
    """Strictly descending: sorted distinct, then read backwards by the reference under test."""
    return {"kind": "intArray", "n": n, "min": lo, "max": hi, "sorted": True, "distinct": True,
            "descending": True}

def one_missing(n):
    """n distinct sorted values drawn from 0..n, so exactly one of that range is absent."""
    return {"kind": "intArray", "n": n, "min": 0, "maxIsN": True, "maxOffset": 0,
            "distinct": True, "sorted": True}

def one_missing_r(nmin, nmax):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": 0, "maxIsN": True, "maxOffset": 0,
            "distinct": True, "sorted": True}

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def longs(n, lo, hi):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi}

def mountain(n, lo, hi):
    return {"kind": "mountain", "n": n, "min": lo, "max": hi}

def mountain_r(nmin, nmax, lo, hi):
    return {"kind": "mountain", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi}

def rotated(n, lo, hi, distinct=True):
    return {"kind": "rotatedSorted", "n": n, "min": lo, "max": hi, "distinct": distinct}

def rotated_r(nmin, nmax, lo, hi, distinct=True):
    return {"kind": "rotatedSorted", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi,
            "distinct": distinct}

def sorted_grid(rows, cols, lo, hi, descending=False):
    s = {"kind": "sortedGrid", "rows": rows, "cols": cols, "min": lo, "max": hi}
    if descending:
        s["descending"] = True
    return s

def grid(rows, cols, lo, hi):
    return {"kind": "intMatrix", "rows": rows, "cols": cols, "min": lo, "max": hi}


# ============================== Stage 0: classic search ==============================
prob(slug="find-in-descending", stage=0, title="Search a Descending List", difficulty="Easy",
 whats="Exactly the search of Many Lookups in a Sorted List with one comparison turned round: the list runs downwards, so it is the LEFT half that holds the larger values.",
 f=fn("findAllDesc", "int[]", ("int[]", "desc"), ("int[]", "targets")),
 statement="""
A leaderboard lists distinct scores from highest to lowest. A lookup service is asked where particular scores sit.

For each entry of `targets`, return its index in `desc`, or `-1` if that score is not on the board. `desc` is in strictly decreasing order.
""", constraints=["1 <= desc.length <= 2 * 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= desc[i], targets[j] <= 10^9", "desc is in strictly decreasing order"],
 hints=["Write down what you know about the halves once you have compared the middle score with the target.",
        "Which half holds the scores LARGER than the middle one here, and which held them in the ascending version?",
        "Does anything else about the search have to change, or only that one test?"],
 trigger="“Sorted the other way round” → the same halving, with the comparison flipped.",
 examples=[([[9, 7, 4, 1], [7, 5]], [1, -1], "7 sits at index 1; 5 is not on the board."),
           ([[5], [5]], [0], ""),
           ([[3, 2, 1], [1, 3]], [2, 0], "")],
 tests=[[[1], [1]], [[1], [2]], [[2, 1], [1]], [[5, 3, 1], [3]], [[1000000000, -1000000000], [0]],
        [[4, 3, 2, 1], [4, 1]]],
 gen=[{"seed": 8001, "count": 2, "args": [desc(200000, -1000000000, 1000000000),
                                          arr(100000, -1000000000, 1000000000)]},
      {"seed": 8002, "count": 1, "args": [desc(200000, 1, 300000), arr(100000, 1, 300000)]},
      {"seed": 8003, "count": 1, "args": [desc(200000, 1, 1000000000), arr(100000, -1000000000, 0)]}],
 cross=[{"seed": 1401, "count": 250, "args": [desc(10, -12, 12), arrr(1, 8, -14, 14)]},
        {"seed": 1402, "count": 150, "args": [desc(5, 1, 9), arrr(1, 6, 0, 10)]}],
 ref="""
    public int[] findAllDesc(int[] desc, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            int lo = 0, hi = desc.length - 1, at = -1;
            while (lo <= hi) {
                int mid = lo + (hi - lo) / 2;
                if (desc[mid] == targets[q]) {
                    at = mid;
                    break;
                }
                // the list runs downwards, so a middle that is too big means the target is to its right
                if (desc[mid] > targets[q]) lo = mid + 1;
                else hi = mid - 1;
            }
            out[q] = at;
        }
        return out;
    }""",
 brute="""
    public int[] findAllDesc(int[] desc, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            out[q] = -1;
            for (int i = 0; i < desc.length; i++)              // walk the whole board for every lookup
                if (desc[i] == targets[q]) {
                    out[q] = i;
                    break;
                }
        }
        return out;
    }""")

prob(slug="floor-and-ceiling", stage=0, title="Floor and Ceiling", difficulty="Easy",
 whats="Where Would It Go? found the one place a value belongs; naming the neighbour on each side of that place is the same boundary read twice.",
 f=fn("floorCeil", "int[][]", ("int[]", "sorted"), ("int[][]", "queries")),
 statement="""
A hardware shop stocks drill bits in distinct ascending sizes. For a requested size the counter needs the largest bit that is no bigger than it, and the smallest bit that is no smaller.

Each query is a single number `q`. For each one return `[i, j]` where `i` is the index of the largest value at most `q` and `j` the index of the smallest value at least `q`. Use `-1` for either when no such value exists. Values in `sorted` are distinct and ascending.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= queries.length <= 10^5",
                  "each queries[j] holds exactly one number",
                  "-10^9 <= sorted[i], queries[j][0] <= 10^9",
                  "sorted is in strictly increasing order"],
 hints=["Suppose you already knew the first index whose value is at least q. What does that index tell you about both answers?",
        "When the requested size is stocked exactly, what should the two answers be?",
        "Which query values make one of the two answers impossible?"],
 trigger="“Nearest value below and above” → find the insertion boundary once and read both sides of it.",
 examples=[([[2, 5, 9], [[5], [6]]], [[1, 1], [1, 2]], "5 is stocked, so it is both answers; 6 sits between 5 and 9."),
           ([[4], [[1]]], [[-1, 0]], "Nothing is 1 or smaller."),
           ([[1, 3], [[9]]], [[1, -1]], "")],
 tests=[[[1], [[1]]], [[1], [[0]]], [[1], [[2]]], [[1, 3, 5], [[3], [4]]],
        [[-1000000000, 1000000000], [[0]]], [[2, 4], [[1], [5]]]],
 gen=[{"seed": 8011, "count": 2, "args": [arr(200000, -1000000000, 1000000000, sorted=True, distinct=True),
                                          grid(100000, 1, -1000000000, 1000000000)]},
      {"seed": 8012, "count": 1, "args": [arr(200000, 1, 300000, sorted=True, distinct=True),
                                          grid(100000, 1, 1, 300000)]},
      {"seed": 8013, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True, distinct=True),
                                          grid(100000, 1, -1000000000, 0)]}],
 cross=[{"seed": 1411, "count": 250, "args": [arr(10, -12, 12, sorted=True, distinct=True),
                                              grid(5, 1, -14, 14)]},
        {"seed": 1412, "count": 150, "args": [arr(5, 1, 9, sorted=True, distinct=True), grid(4, 1, 0, 10)]}],
 ref="""
    public int[][] floorCeil(int[] sorted, int[][] queries) {
        int[][] out = new int[queries.length][];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q][0];
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index whose value is >= want
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= want) hi = mid;
                else lo = mid + 1;
            }
            int ceiling = lo < sorted.length ? lo : -1;
            // that index is the ceiling; the floor is it when exact, otherwise the slot before it
            int floor = lo < sorted.length && sorted[lo] == want ? lo : lo - 1;
            out[q] = new int[]{floor, ceiling};
        }
        return out;
    }""",
 brute="""
    public int[][] floorCeil(int[] sorted, int[][] queries) {
        int[][] out = new int[queries.length][];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q][0], floor = -1, ceiling = -1;
            for (int i = 0; i < sorted.length; i++) {           // scan the whole rack for every request
                if (sorted[i] <= want) floor = i;
                if (sorted[i] >= want && ceiling < 0) ceiling = i;
            }
            out[q] = new int[]{floor, ceiling};
        }
        return out;
    }""")

prob(slug="integer-cube-root", stage=0, title="Integer Cube Root", difficulty="Easy",
 whats="Whole-Number Square Root with a cube in place of a square: the same answer search, and the same care that the test never overflows. Both run in about sixty steps however large x is, which is the point.",
 f=fn("floorCbrt", "long", ("long", "x")),
 statement="""
A packing plant ships goods in cubical crates and wants the largest whole edge length whose crate volume does not exceed `x`.

Return the largest whole number `m` with `m * m * m <= x`.
""", constraints=["0 <= x <= 10^18",
                  "the answer fits comfortably in 10^6, but x does not fit in a 32-bit integer"],
 hints=["If a cube of edge m fits, what do you know about every smaller edge?",
        "That makes the answers a run of yes followed by a run of no. Where does the search have to land?",
        "How large can the answer possibly be when x is 10^18, and what does that say about the starting range?"],
 trigger="“Largest m with f(m) <= x, f increasing” → binary search the boundary rather than counting upwards.",
 examples=[([27], 3, "3 cubed is exactly 27."),
           ([26], 2, "3 cubed overshoots, so 2 is the largest that fits."),
           ([0], 0, "")],
 tests=[[1], [7], [8], [999999999999999999], [1000000000000000000], [124]],
 gen=[{"seed": 8021, "count": 1, "args": [K(1000000000000000000)]},
      {"seed": 8022, "count": 1, "args": [K(999999999999999999)]},
      {"seed": 8023, "count": 1, "args": [I(0, 2000000000)]},
      {"seed": 8024, "count": 1, "args": [K(0)]}],
 cross=[{"seed": 1421, "count": 250, "args": [I(0, 100000)]},
        {"seed": 1422, "count": 150, "args": [I(0, 1000000000)]},
        {"seed": 1423, "count": 60, "args": [I(0, 30)]}],
 ref="""
    public long floorCbrt(long x) {
        long lo = 0, hi = 1000000;                              // a million cubed is exactly 10^18
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (mid * mid * mid <= x) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }""",
 brute="""
    public long floorCbrt(long x) {
        long m = 0;
        while ((m + 1) * (m + 1) * (m + 1) <= x) m++;           // count upwards one edge at a time
        return m;
    }""")

prob(slug="exact-root", stage=0, title="Exact kth Root", difficulty="Medium",
 whats="Is It a Perfect Square? with the power as a parameter: the same yes-or-no search, except raising the guess has to stop the moment it passes x or a long would wrap round.",
 f=fn("exactRoot", "long", ("long", "x"), ("int", "k")),
 statement="""
A puzzle asks whether a number is a whole power: given `x` and `k`, is there a whole number `m` at least `1` with `m` multiplied by itself `k` times equal to `x`?

Return that `m`, or `-1` if there is none.
""", constraints=["1 <= x <= 10^18", "2 <= k <= 60",
                  "m^k must be compared with x without ever overflowing a 64-bit integer"],
 hints=["As m grows by one, what does m^k do? What does that let you do with the candidates?",
        "Working out m^k by multiplying k times can fly past 10^18 long before it is finished. How do you stop that?",
        "How large can m be when k is 2, and when k is 60?"],
 trigger="“Is x an exact kth power?” → binary search m, with a power routine that bails out as soon as it passes x.",
 examples=[([27, 3], 3, "3 multiplied by itself three times is 27."),
           ([26, 3], -1, "No whole number cubes to 26."),
           ([1, 60], 1, "One to any power is one.")],
 tests=[[1, 2], [4, 2], [5, 2], [1152921504606846976, 60], [1000000000000000000, 2], [8, 3]],
 gen=[{"seed": 8031, "count": 1, "args": [K(1000000000000000000), K(2)]},
      {"seed": 8032, "count": 1, "args": [K(999999999999999999), K(2)]},
      {"seed": 8033, "count": 1, "args": [I(1, 1000000000), K(3)]},
      {"seed": 8034, "count": 1, "args": [K(1152921504606846976), K(60)]}],
 cross=[{"seed": 1431, "count": 150, "args": [I(1, 1000), I(2, 10)]},
        {"seed": 1432, "count": 150, "args": [I(1, 100000), I(2, 4)]},
        {"seed": 1433, "count": 100, "args": [I(1, 64), I(2, 60)]}],
 ref="""
    public long exactRoot(long x, int k) {
        long lo = 1, hi = 1000000000L;                          // even a square root cannot pass this
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            int cmp = comparePower(mid, k, x);
            if (cmp == 0) return mid;
            if (cmp < 0) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }

    // -1, 0 or 1 as m^k is below, equal to or above x, giving up the moment it passes x
    private int comparePower(long m, int k, long x) {
        long raised = 1;
        for (int i = 0; i < k; i++) {
            if (raised > x / m) return 1;                       // raised * m would overshoot
            raised *= m;
            if (raised > x) return 1;
        }
        return raised == x ? 0 : -1;
    }""",
 brute="""
    public long exactRoot(long x, int k) {
        for (long m = 1; m <= 1000000000L; m++) {                // try every candidate in turn
            long raised = 1;
            boolean over = false;
            for (int i = 0; i < k && !over; i++) {
                if (raised > x / m) over = true;
                else raised *= m;
                if (raised > x) over = true;
            }
            if (!over && raised == x) return m;
            if (over && m > 1) return -1;                        // past here every power only grows
        }
        return -1;
    }""")

# ============================== Stage 1: finding boundaries ==============================
prob(slug="count-occurrences", stage=1, title="How Many Copies?", difficulty="Easy",
 whats="First and Last Position found both ends of a run of equal values; subtracting one boundary from the other turns those two searches straight into a count.",
 f=fn("countOccurrences", "int[]", ("int[]", "sorted"), ("int[]", "targets")),
 statement="""
A library's sorted catalogue lists one line per copy of a book, so popular titles appear many times over. The desk is asked how many copies of particular titles there are.

For each entry of `targets`, return how many times it appears in `sorted`. `sorted` is in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= sorted[i], targets[j] <= 10^9", "sorted is in non-decreasing order"],
 hints=["All the copies of one title sit together. What two positions describe that block?",
        "If you knew the first index holding the title and the first index holding anything larger, what could you work out?",
        "What do those two boundaries come out as when the title is not in the catalogue at all?"],
 trigger="“How many times does x occur in sorted data?” → upper boundary minus lower boundary.",
 examples=[([[1, 2, 2, 2, 5], [2, 3]], [3, 0], "There are three 2s and no 3s."),
           ([[7], [7]], [1], ""),
           ([[1, 1], [1]], [2], "")],
 tests=[[[1], [1]], [[1], [2]], [[1, 1, 1], [1]], [[1, 2, 3], [2]], [[-1000000000, 1000000000], [0]],
        [[2, 2, 3, 3], [3]]],
 gen=[{"seed": 8041, "count": 2, "args": [arr(200000, 1, 1000, sorted=True), arr(100000, 1, 1000)]},
      {"seed": 8042, "count": 1, "args": [arr(200000, 7, 7, sorted=True), arr(100000, 7, 7)]},
      {"seed": 8043, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 0)]}],
 cross=[{"seed": 1441, "count": 250, "args": [arrr(1, 10, 1, 5, sorted=True), arrr(1, 8, 0, 6)]},
        {"seed": 1442, "count": 150, "args": [arrr(1, 6, 1, 3, sorted=True), arrr(1, 6, 1, 4)]}],
 ref="""
    public int[] countOccurrences(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++)
            // the first index past the title, less the first index holding it
            out[q] = bound(sorted, targets[q] + 1) - bound(sorted, targets[q]);
        return out;
    }

    // the first index whose value is at least want
    private int bound(int[] sorted, long want) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] >= want) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }""",
 brute="""
    public int[] countOccurrences(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++)
            for (int x : sorted)                               // count the whole catalogue for every title
                if (x == targets[q]) out[q]++;
        return out;
    }""")

prob(slug="closest-values", stage=1, title="Nearest Stocked Size", difficulty="Medium",
 whats="How Many in Range? used the boundary to measure a span; here the boundary names the only two candidates that can be nearest, and you pick between them.",
 f=fn("closestValues", "int[]", ("int[]", "sorted"), ("int[]", "queries")),
 statement="""
A tyre depot stocks wheels in ascending sizes. For each size a customer asks for, the depot offers the stocked size closest to it.

For each entry of `queries`, return the value in `sorted` nearest to it. When two stocked sizes are equally near, return the **smaller** one. `sorted` is in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= queries.length <= 10^5",
                  "-10^9 <= sorted[i], queries[j] <= 10^9", "sorted is in non-decreasing order"],
 hints=["Once you know where the asked-for size would be inserted, how many stocked sizes could possibly be the nearest?",
        "Which two are they, and what has to be checked before reading either of them?",
        "The two candidates are the same distance away. Which does the rule ask for, and which side is that?"],
 trigger="“Nearest value in sorted data” → the insertion boundary, then compare its two neighbours.",
 examples=[([[2, 5, 9], [6, 100]], [5, 9], "6 is one away from 5 and three from 9; 100 is past the end."),
           ([[1, 3], [2]], [1], "Both are one away, so the smaller wins."),
           ([[4], [4]], [4], "")],
 tests=[[[1], [1]], [[1], [-5]], [[1], [5]], [[1, 2, 3], [2]], [[-1000000000, 1000000000], [0]],
        [[2, 4], [3]]],
 gen=[{"seed": 8051, "count": 2, "args": [arr(200000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000)]},
      {"seed": 8052, "count": 1, "args": [arr(200000, 1, 300000, sorted=True), arr(100000, 1, 300000)]},
      {"seed": 8053, "count": 1, "args": [arr(200000, 5, 5, sorted=True), arr(100000, -10, 10)]}],
 cross=[{"seed": 1451, "count": 250, "args": [arrr(1, 10, -12, 12, sorted=True), arrr(1, 8, -14, 14)]},
        {"seed": 1452, "count": 150, "args": [arrr(1, 6, 1, 9, sorted=True), arrr(1, 6, 0, 10)]}],
 ref="""
    public int[] closestValues(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q];
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index at or above the request
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= want) hi = mid;
                else lo = mid + 1;
            }
            if (lo == 0) out[q] = sorted[0];
            else if (lo == sorted.length) out[q] = sorted[sorted.length - 1];
            else {
                long below = (long) want - sorted[lo - 1], above = (long) sorted[lo] - want;
                out[q] = below <= above ? sorted[lo - 1] : sorted[lo];   // a tie takes the smaller side
            }
        }
        return out;
    }""",
 brute="""
    public int[] closestValues(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            long best = Long.MAX_VALUE;
            for (int x : sorted) {                              // weigh up every stocked size, every time
                long gap = Math.abs((long) x - queries[q]);
                if (gap < best || (gap == best && x < out[q])) {
                    best = gap;
                    out[q] = x;
                }
            }
        }
        return out;
    }""")

prob(slug="previous-smaller", stage=1, title="Last One Below", difficulty="Easy",
 whats="Next Letter Round the Dial looked for the first value strictly above the target; this is the same boundary read from the other side, naming the last value strictly below it.",
 f=fn("prevSmaller", "int[]", ("int[]", "sorted"), ("int[]", "queries")),
 statement="""
A ticket office posts a sorted list of price bands, and the same band may be listed more than once. For a given budget the clerk needs the last band on the list that is strictly cheaper than it.

For each entry of `queries`, return the index of the **last** value in `sorted` that is strictly less than it, or `-1` if there is none. `sorted` is in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= queries.length <= 10^5",
                  "-10^9 <= sorted[i], queries[j] <= 10^9", "sorted is in non-decreasing order"],
 hints=["The earlier rung found the first index whose value is big enough. What sits immediately before that index?",
        "Why does it matter that the comparison is strict here?",
        "Which budgets leave no answer at all?"],
 trigger="“Last value strictly below x” → the lower boundary for x, minus one.",
 examples=[([[1, 3, 3, 7], [3, 1]], [0, -1], "Only the 1 is below 3; nothing is below 1."),
           ([[2, 2], [5]], [1], "Both are below, and the last of them is at index 1."),
           ([[4], [4]], [-1], "")],
 tests=[[[1], [1]], [[1], [2]], [[1], [0]], [[1, 1, 1], [2]], [[-1000000000, 1000000000], [0]],
        [[1, 2, 3], [3]]],
 gen=[{"seed": 8061, "count": 2, "args": [arr(200000, 1, 1000, sorted=True), arr(100000, 1, 1000)]},
      {"seed": 8062, "count": 1, "args": [arr(200000, 7, 7, sorted=True), arr(100000, 7, 7)]},
      {"seed": 8063, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000)]}],
 cross=[{"seed": 1461, "count": 250, "args": [arrr(1, 10, 1, 5, sorted=True), arrr(1, 8, 0, 6)]},
        {"seed": 1462, "count": 150, "args": [arrr(1, 6, 1, 3, sorted=True), arrr(1, 6, 1, 4)]}],
 ref="""
    public int[] prevSmaller(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index NOT strictly below it
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= queries[q]) hi = mid;
                else lo = mid + 1;
            }
            out[q] = lo - 1;                                     // so the one before it is the last below
        }
        return out;
    }""",
 brute="""
    public int[] prevSmaller(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            out[q] = -1;
            for (int i = 0; i < sorted.length; i++)             // walk the whole list for every budget
                if (sorted[i] < queries[q]) out[q] = i;
        }
        return out;
    }""")

prob(slug="row-most-ones", stage=1, title="The Busiest Row", difficulty="Easy",
 whats="Count the Negatives found a boundary in each row and added the counts up; this keeps the best row instead of the total, so each row still costs one search rather than a walk.",
 f=fn("rowMostOnes", "int[]", ("int[][]", "grid")),
 statement="""
A seating chart marks each seat as empty (`0`) or taken (`1`), and every row fills from the far end, so each row reads as a block of `0`s followed by a block of `1`s.

Return `[row, taken]` for the row holding the most taken seats, where `taken` is how many that is. If several rows hold equally many, return the **smallest** row index.
""", constraints=["1 <= rows, cols", "rows * cols <= 2 * 10^5",
                  "grid[r][c] is 0 or 1",
                  "every row is a block of 0s followed by a block of 1s"],
 hints=["Inside one row, what question would a binary search answer?",
        "Once you know where the 1s start in a row, how many are there?",
        "How many rows can share the best count, and which of them does the rule ask for?"],
 trigger="“Best row of a row-sorted grid” → one boundary search per row, keeping the winner.",
 examples=[([[[0, 1], [0, 0]]], [0, 1], "The first row has one taken seat and the second none."),
           ([[[0, 0], [0, 0]]], [0, 0], "No seat is taken, so the first row wins the tie."),
           ([[[1, 1], [0, 1]]], [0, 2], "")],
 tests=[[[[0]]], [[[1]]], [[[0], [1]]], [[[0, 1], [0, 1]]], [[[1, 1, 1]]], [[[0, 0, 1], [0, 1, 1]]]],
 gen=[{"seed": 8071, "count": 1, "args": [sorted_grid(400, 500, 0, 1)]},
      {"seed": 8072, "count": 1, "args": [sorted_grid(2, 100000, 0, 1)]},
      {"seed": 8073, "count": 1, "args": [sorted_grid(100000, 2, 0, 1)]},
      {"seed": 8074, "count": 1, "args": [sorted_grid(450, 444, 0, 1)]}],
 cross=[{"seed": 1471, "count": 250, "args": [sorted_grid(4, 5, 0, 1)]},
        {"seed": 1472, "count": 150, "args": [sorted_grid(3, 3, 0, 1)]},
        {"seed": 1473, "count": 60, "args": [sorted_grid(1, 6, 0, 1)]}],
 ref="""
    public int[] rowMostOnes(int[][] grid) {
        int bestRow = 0, bestTaken = 0;
        for (int r = 0; r < grid.length; r++) {
            int lo = 0, hi = grid[r].length;
            while (lo < hi) {                                   // the first column holding a 1
                int mid = lo + (hi - lo) / 2;
                if (grid[r][mid] == 1) hi = mid;
                else lo = mid + 1;
            }
            int taken = grid[r].length - lo;
            if (taken > bestTaken) {                            // strictly greater, so a tie keeps the earlier row
                bestTaken = taken;
                bestRow = r;
            }
        }
        return new int[]{bestRow, bestTaken};
    }""",
 brute="""
    public int[] rowMostOnes(int[][] grid) {
        int bestRow = 0, bestTaken = 0;
        for (int r = 0; r < grid.length; r++) {
            int taken = 0;
            for (int c = 0; c < grid[r].length; c++) taken += grid[r][c];   // count the row seat by seat
            if (taken > bestTaken) {
                bestTaken = taken;
                bestRow = r;
            }
        }
        return new int[]{bestRow, bestTaken};
    }""")

prob(slug="h-index-sorted", stage=1, title="The h-Index", difficulty="Medium",
 whats="Where Would It Go? searched for a value's place; here the test compares a value with its own distance from the END of the list, which still splits the list into a NO run and a YES run.",
 f=fn("hIndex", "int", ("int[]", "citations")),
 statement="""
A researcher's papers are listed with their citation counts in non-decreasing order. Their **h-index** is the largest `h` such that at least `h` of the papers have `h` or more citations each.

Return the h-index.
""", constraints=["1 <= citations.length <= 2 * 10^5", "0 <= citations[i] <= 10^9",
                  "citations is in non-decreasing order"],
 hints=["If you take the papers from index i to the end, how many papers is that?",
        "For that block to count towards h, what must be true of citations[i]?",
        "As i moves right, that test goes from failing to passing and never back. What does that let you do?"],
 trigger="“Largest h with h papers at h citations” → binary search the first index where citations[i] >= n − i.",
 examples=[([[0, 1, 3, 5, 6]], 3, "Three papers have at least three citations each."),
           ([[0, 0]], 0, "No paper has even one citation to spare."),
           ([[100]], 1, "")],
 tests=[[[0]], [[1]], [[0, 0, 0]], [[1, 1, 1]], [[0, 1000000000]], [[1, 2, 3, 4, 5]]],
 gen=[{"seed": 8081, "count": 2, "args": [arr(200000, 0, 1000000000, sorted=True)]},
      {"seed": 8082, "count": 1, "args": [arr(200000, 0, 0, sorted=True)]},
      {"seed": 8083, "count": 1, "args": [arr(200000, 0, 200000, sorted=True)]}],
 cross=[{"seed": 1481, "count": 250, "args": [arrr(1, 12, 0, 12, sorted=True)]},
        {"seed": 1482, "count": 150, "args": [arrr(1, 8, 0, 4, sorted=True)]}],
 ref="""
    public int hIndex(int[] citations) {
        int n = citations.length, lo = 0, hi = n;
        while (lo < hi) {                                       // the first paper with enough citations
            int mid = lo + (hi - lo) / 2;
            if (citations[mid] >= n - mid) hi = mid;
            else lo = mid + 1;
        }
        return n - lo;                                           // everything from there on counts
    }""",
 brute="""
    public int hIndex(int[] citations) {
        int n = citations.length;
        for (int h = n; h >= 1; h--) {                           // try every h, counting the papers each time
            int enough = 0;
            for (int c : citations) if (c >= h) enough++;
            if (enough >= h) return h;
        }
        return 0;
    }""")

# ============================== Stage 2: hidden order ==============================
prob(slug="mountain-search", stage=2, title="Finding a Height on the Mountain", difficulty="Medium",
 whats="Top of the Mountain found the summit; splitting the climb there leaves two ordinary sorted runs, so this is three searches in a row — one for the peak, one up and one down.",
 f=fn("searchMountain", "int", ("int[]", "mountain"), ("int", "target")),
 statement="""
A survey records the height of a ridge at each step: the heights rise strictly to a single summit and then fall strictly away from it.

Return the smallest index at which the height equals `target`, or `-1` if that height is never recorded.
""", constraints=["3 <= mountain.length <= 2 * 10^5", "-10^9 <= mountain[i], target <= 10^9",
                  "mountain rises strictly to one summit and then falls strictly"],
 hints=["The ridge is not sorted, but it is made of parts that are. Which parts, and what separates them?",
        "Once you know where the summit is, what kind of search does each part need?",
        "The height may appear on both sides. Which answer does the question ask for, and so which side do you try first?"],
 trigger="“Search a rise-then-fall array” → find the summit, then search the rising half and the falling half.",
 examples=[([[1, 4, 9, 5, 2], 5], 3, "The 5 appears only on the way down."),
           ([[1, 5, 2], 5], 1, "The summit itself."),
           ([[1, 3, 1], 9], -1, "")],
 tests=[[[1, 2, 1], 1], [[1, 2, 1], 2], [[1, 2, 1], 3], [[1, 5, 9, 4, 3], 3], [[-5, 0, -5], -5],
        [[1, 2, 3, 2, 1], 2]],
 gen=[{"seed": 8091, "count": 2, "args": [mountain(200000, -1000000000, 1000000000),
                                          I(-1000000000, 1000000000)]},
      {"seed": 8092, "count": 1, "args": [mountain(200000, 1, 300000), I(1, 300000)]},
      {"seed": 8093, "count": 1, "args": [mountain(200000, 1, 1000000000), K(-7)]}],
 cross=[{"seed": 1491, "count": 250, "args": [mountain_r(3, 12, 1, 14), I(0, 15)]},
        {"seed": 1492, "count": 150, "args": [mountain_r(3, 7, 1, 8), I(1, 9)]}],
 ref="""
    public int searchMountain(int[] mountain, int target) {
        int lo = 0, hi = mountain.length - 1;
        while (lo < hi) {                                       // the summit: where the rise stops
            int mid = lo + (hi - lo) / 2;
            if (mountain[mid] < mountain[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo;
        int up = search(mountain, 0, peak, target, true);        // the earliest answer is on the way up
        if (up >= 0) return up;
        return search(mountain, peak + 1, mountain.length - 1, target, false);
    }

    private int search(int[] a, int lo, int hi, int target, boolean rising) {
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (a[mid] == target) return mid;
            boolean goRight = rising ? a[mid] < target : a[mid] > target;
            if (goRight) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }""",
 brute="""
    public int searchMountain(int[] mountain, int target) {
        for (int i = 0; i < mountain.length; i++)               // read the whole ridge from the start
            if (mountain[i] == target) return i;
        return -1;
    }""")

prob(slug="rotation-count", stage=2, title="How Far Was It Turned?", difficulty="Easy",
 whats="Smallest After a Rotation found the smallest value; the number of turns is just where that value ended up, so the same search answers a different question.",
 f=fn("rotationCount", "int", ("int[]", "nums")),
 statement="""
A combination dial was loaded with distinct numbers in increasing order and then turned to the right some number of places, each turn moving every number one place along and bringing the last one round to the front.

Return how many turns were made. A dial that was never turned counts as `0`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "nums is a rotation of a strictly increasing list of distinct values"],
 hints=["Write out a short list and turn it a few places. Where does the smallest number end up each time?",
        "So which earlier rung already does all the work?",
        "What does that index come out as when the dial was never turned at all?"],
 trigger="“How many rotations?” → the index of the smallest value.",
 examples=[([[4, 5, 1, 2, 3]], 2, "The 1 has moved two places along."),
           ([[1, 2, 3]], 0, "It was never turned."),
           ([[2, 1]], 1, "")],
 tests=[[[1]], [[1, 2]], [[2, 1]], [[3, 4, 5, 1, 2]], [[-1000000000, 1000000000]], [[2, 3, 4, 5, 1]]],
 gen=[{"seed": 8101, "count": 2, "args": [rotated(200000, -1000000000, 1000000000)]},
      {"seed": 8102, "count": 1, "args": [rotated(200000, 1, 300000)]},
      {"seed": 8103, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True, distinct=True)]}],
 cross=[{"seed": 1501, "count": 250, "args": [rotated_r(1, 12, 1, 40)]},
        {"seed": 1502, "count": 150, "args": [rotated_r(1, 7, 1, 20)]}],
 ref="""
    public int rotationCount(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            // a middle above the last value means the wrap, and so the smallest, is further right
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }""",
 brute="""
    public int rotationCount(int[] nums) {
        int at = 0;
        for (int i = 1; i < nums.length; i++)                   // look at every number to find the smallest
            if (nums[i] < nums[at]) at = i;
        return at;
    }""")

prob(slug="rotated-min-dups", stage=2, title="Smallest After a Rotation, With Repeats", difficulty="Medium",
 whats="Smallest After a Rotation with repeats allowed, exactly as Rotated, With Repeats does for searching: when the middle and the last value match, neither half can be ruled out, so give up just one position.",
 f=fn("rotatedMinDups", "int", ("int[]", "nums")),
 statement="""
The same dial as before, except the numbers loaded onto it need not be distinct, so the same number may appear several times.

Return the smallest number on the dial.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "nums is a rotation of a non-decreasing list"],
 hints=["Compare the middle number with the last one. What can you conclude when it is larger, and when it is smaller?",
        "Now suppose they are equal. What do you actually learn about where the smallest number is?",
        "If neither half can be thrown away, what is the least you can safely discard — and is the answer still safe?"],
 trigger="“Rotated with duplicates” → the same halving, and on a tie step the far end in by one.",
 examples=[([[3, 3, 1, 3]], 1, "The 1 is the smallest, though the 3s hide which side it is on."),
           ([[2, 2, 2]], 2, "Every number is the same."),
           ([[5, 1, 2]], 1, "")],
 tests=[[[1]], [[1, 1]], [[2, 1]], [[1, 1, 1, 1]], [[3, 1, 3, 3, 3]], [[-1000000000, -1000000000]]],
 gen=[{"seed": 8111, "count": 2, "args": [rotated(200000, 1, 3, distinct=False)]},
      {"seed": 8112, "count": 1, "args": [rotated(200000, 1, 1, distinct=False)]},
      {"seed": 8113, "count": 1, "args": [rotated(200000, -1000000000, 1000000000, distinct=False)]}],
 cross=[{"seed": 1511, "count": 250, "args": [rotated_r(1, 12, 1, 3, distinct=False)]},
        {"seed": 1512, "count": 150, "args": [rotated_r(1, 8, 1, 2, distinct=False)]}],
 ref="""
    public int rotatedMinDups(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else hi--;                                          // a tie rules nothing out, so give up one slot
        }
        return nums[lo];
    }""",
 brute="""
    public int rotatedMinDups(int[] nums) {
        int best = nums[0];
        for (int x : nums) best = Math.min(best, x);            // just look at all of them
        return best;
    }""")

prob(slug="missing-from-sorted", stage=2, title="The Gap in the Sequence", difficulty="Easy",
 whats="The Value Without a Partner compared a value with its own index to find where the pattern breaks; the same comparison finds the one number missing from a run.",
 f=fn("missingFromSorted", "int", ("int[]", "nums")),
 statement="""
A cloakroom issues tickets numbered from `0` upwards and all but one have been handed back, sorted into order. The returned tickets are distinct.

Given the `n` returned tickets, which are `n` distinct values taken from `0` to `n`, return the one value from that range that is missing.
""", constraints=["1 <= nums.length <= 2 * 10^5",
                  "nums holds distinct values from 0 to nums.length, in strictly increasing order"],
 hints=["Before the gap, how does each value compare with the index it sits at? And after it?",
        "That makes the array a run of matches followed by a run of mismatches. What does that let you search for?",
        "What should come back when no ticket inside the range is missing at all?"],
 trigger="“One value missing from 0..n, sorted” → binary search the first index where nums[i] differs from i.",
 examples=[([[0, 1, 3]], 2, "The 2 was never handed back."),
           ([[1, 2]], 0, "The gap is right at the start."),
           ([[0, 1]], 2, "Everything below the top was returned, so the top is missing.")],
 tests=[[[0]], [[1]], [[0, 1, 2]], [[1, 2, 3]], [[0, 2]], [[0, 1, 2, 4]]],
 # n distinct values drawn from 0..n leaves exactly one of that range out, which is the promise
 gen=[{"seed": 8121, "count": 2, "args": [one_missing(200000)]},
      {"seed": 8122, "count": 1, "args": [one_missing(199999)]},
      {"seed": 8123, "count": 1, "args": [one_missing(123457)]}],
 cross=[{"seed": 1521, "count": 250, "args": [one_missing_r(1, 12)]},
        {"seed": 1522, "count": 150, "args": [one_missing_r(1, 6)]}],
 ref="""
    public int missingFromSorted(int[] nums) {
        int lo = 0, hi = nums.length;
        while (lo < hi) {                                       // the first slot whose ticket is not its index
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] != mid) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }""",
 brute="""
    public int missingFromSorted(int[] nums) {
        for (int i = 0; i < nums.length; i++)                   // walk until the ticket stops matching
            if (nums[i] != i) return i;
        return nums.length;
    }""")

prob(slug="kth-missing", stage=2, title="The k-th Number Never Issued", difficulty="Medium",
 whats="The Gap in the Sequence searched for the single break in a run; counting how many numbers are missing BEFORE each index turns that into a search for the k-th gap, and that count is itself increasing.",
 f=fn("kthMissing", "int", ("int[]", "sorted"), ("int", "k")),
 statement="""
A club issues membership numbers from `1` upwards but skips some, and the numbers actually issued are listed in strictly increasing order.

Return the `k`-th smallest positive whole number that was **not** issued.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= k <= 10^9",
                  "1 <= sorted[i] <= 10^9", "sorted is in strictly increasing order"],
 hints=["Look at the value sitting at index i. How many numbers below it are not on the list?",
        "Work that count out in terms of sorted[i] and i, and check it on a short example.",
        "As i moves right, what does that count do — and what does that let you search for?"],
 trigger="“The k-th missing number” → the gap count before each index is increasing, so binary search it.",
 examples=[([[2, 3, 7], 2], 4, "The numbers never issued run 1, 4, 5, 6, …, so the second of them is 4."),
           ([[1, 2, 3], 1], 4, "Nothing below 4 was skipped."),
           ([[5], 3], 3, "")],
 tests=[[[1], 1], [[2], 1], [[1, 2, 3], 2], [[2, 4, 6], 3], [[1000000000], 1], [[1, 3], 1]],
 gen=[{"seed": 8131, "count": 2, "args": [arr(200000, 1, 1000000000, sorted=True, distinct=True),
                                          I(1, 1000000000)]},
      {"seed": 8132, "count": 1, "args": [arr(200000, 1, 400000, sorted=True, distinct=True), I(1, 100000)]},
      {"seed": 8133, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True, distinct=True), K(1)]}],
 cross=[{"seed": 1531, "count": 250, "args": [arrr(1, 10, 1, 20, sorted=True, distinct=True), I(1, 25)]},
        {"seed": 1532, "count": 150, "args": [arrr(1, 6, 1, 10, sorted=True, distinct=True), I(1, 12)]}],
 ref="""
    public int kthMissing(int[] sorted, int k) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {                                       // the first index with k or more gaps before it
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] - mid - 1 >= k) hi = mid;
            else lo = mid + 1;
        }
        // lo numbers were issued below the answer, so the k-th gap is k places past them
        return lo + k;
    }""",
 brute="""
    public int kthMissing(int[] sorted, int k) {
        int at = 0, found = 0;
        for (int v = 1; ; v++) {                                 // count upwards through every number
            if (at < sorted.length && sorted[at] == v) at++;
            else if (++found == k) return v;
        }
    }""")

# ============================== Stage 3: binary search on the answer ==============================
prob(slug="check-first", stage=3, title="Could She Finish at This Speed?", difficulty="Easy",
 whats="The feasibility test on its own, with no search wrapped round it yet: How Fast Must She Eat? is exactly this check placed inside the boundary hunt of Where Would It Go?.",
 f=fn("canFinish", "boolean", ("int[]", "piles"), ("int", "hours"), ("int", "speed")),
 statement="""
A keeper has several piles of feed and a fixed number of hours. In one hour she takes `speed` units from a single pile; if that pile holds less than `speed`, she finishes it and the hour is still used up.

Return `true` if every pile can be cleared within `hours` hours at that speed.
""", constraints=["1 <= piles.length <= 2 * 10^5", "1 <= piles[i] <= 10^9",
                  "1 <= hours <= 10^9", "1 <= speed <= 10^9",
                  "the total of the hours needed can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["How many hours does one pile take on its own, given the speed?",
        "A pile of 7 at a speed of 3 takes three hours, not two and a bit. How do you get that from whole-number division?",
        "How large can the total get, and does it still fit where you are keeping it?"],
 trigger="“Can it be done within the budget?” → add up the cost per item with rounding up, in 64-bit arithmetic.",
 examples=[([[3, 6, 7], 6, 3], True, "The piles take one, two and three hours, which is six in all."),
           ([[3, 6, 7], 5, 3], False, "Six hours are needed and only five are available."),
           ([[1], 1, 1000000000], True, "")],
 tests=[[[1], 1, 1], [[1], 1, 2], [[2], 1, 1], [[1000000000], 1, 1000000000],
        [[1000000000, 1000000000], 2, 1000000000], [[5, 5], 3, 2]],
 gen=[{"seed": 8141, "count": 2, "args": [arr(200000, 1, 1000000000), K(1000000000), K(1)]},
      {"seed": 8142, "count": 1, "args": [arr(200000, 1, 1000000000), K(200000), K(1000000000)]},
      {"seed": 8143, "count": 1, "args": [arr(200000, 1, 1000), K(1000000), K(7)]}],
 cross=[{"seed": 1541, "count": 250, "args": [arrr(1, 10, 1, 12), I(1, 14), I(1, 6)]},
        {"seed": 1542, "count": 150, "args": [arrr(1, 6, 1, 8), I(1, 10), I(1, 4)]}],
 ref="""
    public boolean canFinish(int[] piles, int hours, int speed) {
        long needed = 0;
        for (int pile : piles) {
            needed += pile / speed;
            if (pile % speed != 0) needed++;                    // a part-hour still costs a whole hour
            if (needed > hours) return false;                   // no point adding the rest up
        }
        return needed <= hours;
    }""",
 brute="""
    public boolean canFinish(int[] piles, int hours, int speed) {
        long needed = 0;
        for (int pile : piles) needed += ((long) pile + speed - 1) / speed;   // the other rounding-up trick
        return needed <= hours;
    }""")

prob(slug="trips-in-time", stage=3, title="When Will the Trips Be Done?", difficulty="Medium",
 whats="How Fast Must She Eat? searched for a speed that fits a time; this searches for the TIME that fits a workload, and the count it tests is a sum of whole-number divisions again.",
 f=fn("minTimeForTrips", "long", ("int[]", "tripTimes"), ("long", "trips")),
 statement="""
A depot runs several buses. Each bus takes the same number of minutes for every trip it makes, given by its entry in `tripTimes`, and starts its next trip the moment one finishes. The buses all run at once.

Return the least number of minutes after which the buses have completed at least `trips` trips between them.
""", constraints=["1 <= tripTimes.length <= 10^5", "1 <= tripTimes[i] <= 10^7",
                  "1 <= trips <= 10^7",
                  "the answer can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["After T minutes, how many trips has one bus finished?",
        "As T grows, does that total ever go down? What does that tell you about the shape of the answers?",
        "What is a safe upper end for the search — a time by which the workload is certainly done?"],
 trigger="“Least time to reach a quota” → binary search the time, counting what is finished by then.",
 examples=[([[1, 2, 3], 5], 3, "By minute 3 the buses have finished three, one and one trips: five in all."),
           ([[2], 1], 2, "One bus, one trip."),
           ([[5, 5], 4], 10, "")],
 tests=[[[1], 1], [[1], 10000000], [[10000000], 1], [[2, 3], 2], [[1, 1], 4], [[10000000, 10000000], 2]],
 gen=[{"seed": 8151, "count": 2, "args": [arr(100000, 1, 10000000), K(10000000)]},
      {"seed": 8152, "count": 1, "args": [arr(100000, 10000000, 10000000), K(10000000)]},
      {"seed": 8153, "count": 1, "args": [arr(100000, 1, 10), K(10000000)]},
      {"seed": 8154, "count": 1, "args": [arr(1, 10000000, 10000000), K(10000000)]}],
 cross=[{"seed": 1551, "count": 250, "args": [arrr(1, 8, 1, 12), I(1, 20)]},
        {"seed": 1552, "count": 150, "args": [arrr(1, 5, 1, 6), I(1, 12)]}],
 ref="""
    public long minTimeForTrips(int[] tripTimes, long trips) {
        long fastest = Integer.MAX_VALUE;
        for (int t : tripTimes) fastest = Math.min(fastest, t);
        long lo = 1, hi = fastest * trips;                      // the quickest bus alone could manage it by then
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (done(tripTimes, mid, trips)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean done(int[] tripTimes, long minutes, long trips) {
        long total = 0;
        for (int t : tripTimes) {
            total += minutes / t;
            if (total >= trips) return true;                    // stop before the sum can run away
        }
        return false;
    }""",
 brute="""
    public long minTimeForTrips(int[] tripTimes, long trips) {
        for (long minutes = 1; ; minutes++) {                   // try every minute in turn
            long total = 0;
            for (int t : tripTimes) total += minutes / t;
            if (total >= trips) return minutes;
        }
    }""")

prob(slug="smallest-bag-limit", stage=3, title="Smallest Bag After Splitting", difficulty="Medium",
 whats="Smallest Lorry That Still Delivers searched for a capacity the load could be packed into; here the guess is a bag limit and the cost of meeting it is a sum of whole-number divisions.",
 f=fn("minBagLimit", "int", ("int[]", "bags"), ("long", "splits")),
 statement="""
A sorting office has sacks of post. One operation takes a sack and divides it into two non-empty sacks, and at most `splits` operations may be used.

Return the smallest possible size of the largest remaining sack.
""", constraints=["1 <= bags.length <= 10^5", "1 <= bags[i] <= 10^9",
                  "0 <= splits <= 10^9",
                  "the number of operations needed can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["Guess that every sack must end up at `L` or smaller. How many divisions does one sack of size b need?",
        "Try it on a sack of 7 with a limit of 3, and check your formula gives the right count.",
        "As the limit L grows, does the number of divisions needed go up or down?"],
 trigger="“Smallest possible largest part” → guess the limit and add up the splits it costs.",
 examples=[([[9], 2], 3, "Nine splits into three, three and three with two operations."),
           ([[2, 4, 8, 2], 4], 2, "Everything can be brought down to two."),
           ([[5], 0], 5, "No operations are allowed.")],
 tests=[[[1], 0], [[1], 5], [[2], 1], [[1000000000], 0], [[1000000000], 1000000000], [[7, 7], 2]],
 gen=[{"seed": 8161, "count": 2, "args": [arr(100000, 1, 1000000000), K(1000000000)]},
      {"seed": 8162, "count": 1, "args": [arr(100000, 1, 1000000000), K(0)]},
      {"seed": 8163, "count": 1, "args": [arr(100000, 1000000000, 1000000000), K(100000)]},
      {"seed": 8164, "count": 1, "args": [arr(100000, 1, 1000), K(500000)]}],
 cross=[{"seed": 1561, "count": 250, "args": [arrr(1, 8, 1, 16), I(0, 10)]},
        {"seed": 1562, "count": 150, "args": [arrr(1, 5, 1, 9), I(0, 6)]}],
 ref="""
    public int minBagLimit(int[] bags, long splits) {
        int lo = 1, hi = 1;
        for (int b : bags) hi = Math.max(hi, b);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (fits(bags, mid, splits)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean fits(int[] bags, int limit, long splits) {
        long needed = 0;
        for (int b : bags) {
            needed += (b - 1) / limit;                          // a sack of b needs this many cuts
            if (needed > splits) return false;
        }
        return true;
    }""",
 brute="""
    public int minBagLimit(int[] bags, long splits) {
        int biggest = 1;
        for (int b : bags) biggest = Math.max(biggest, b);
        for (int limit = 1; limit <= biggest; limit++) {        // try every limit from the smallest up
            long needed = 0;
            for (int b : bags) needed += (b - 1) / limit;
            if (needed <= splits) return limit;
        }
        return biggest;
    }""")

prob(slug="repair-time", stage=3, title="How Long to Repair Them All?", difficulty="Medium",
 whats="Waiting for the Bouquets searched for a day on which enough had happened; here the guess is a number of minutes and each worker's share needs an exact whole-number square root, never a floating-point one.",
 f=fn("repairTime", "long", ("int[]", "ranks"), ("long", "cars")),
 statement="""
A garage has mechanics of varying rank. A mechanic of rank `r` takes `r * c * c` minutes to repair `c` cars, and all the mechanics work at the same time.

Return the least number of minutes in which `cars` cars can all be repaired.
""", constraints=["1 <= ranks.length <= 10^5", "1 <= ranks[i] <= 100",
                  "1 <= cars <= 10^6",
                  "the answer can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["In `T` minutes, how many cars can one mechanic of rank r get through?",
        "That involves a square root. Why is `Math.sqrt` on its own risky here, and how do you make it exact?",
        "As T grows, the total only goes up. What does that let you search?"],
 trigger="“Least time for a parallel workload” → binary search the time, with an exact integer root per worker.",
 examples=[([[4, 2, 3, 1], 10], 16, "In sixteen minutes the four mechanics manage two, two, two and four cars."),
           ([[1], 1], 1, ""),
           ([[100], 2], 400, "")],
 tests=[[[1], 1], [[100], 1], [[1], 1000000], [[1, 1], 2], [[100, 100], 2], [[5, 5, 5], 3]],
 gen=[{"seed": 8171, "count": 2, "args": [arr(100000, 1, 100), K(1000000)]},
      {"seed": 8172, "count": 1, "args": [arr(100000, 100, 100), K(1000000)]},
      {"seed": 8173, "count": 1, "args": [arr(1, 100, 100), K(1000000)]},
      {"seed": 8174, "count": 1, "args": [arr(100000, 1, 1), K(1000000)]}],
 cross=[{"seed": 1571, "count": 250, "args": [arrr(1, 8, 1, 10), I(1, 30)]},
        {"seed": 1572, "count": 150, "args": [arrr(1, 5, 1, 4), I(1, 15)]}],
 ref="""
    public long repairTime(int[] ranks, long cars) {
        long quickest = 100;
        for (int r : ranks) quickest = Math.min(quickest, r);
        long lo = 1, hi = quickest * cars * cars;               // the best mechanic doing all of them alone
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (enough(ranks, mid, cars)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean enough(int[] ranks, long minutes, long cars) {
        long total = 0;
        for (int r : ranks) {
            total += integerSqrt(minutes / r);                  // r * c * c <= minutes, so c <= sqrt(T / r)
            if (total >= cars) return true;
        }
        return false;
    }

    private long integerSqrt(long v) {
        long root = (long) Math.sqrt((double) v);               // a double is only the opening guess,
        while (root > 0 && root * root > v) root--;             // so it is corrected both ways by hand
        while ((root + 1) * (root + 1) <= v) root++;
        return root;
    }""",
 brute="""
    public long repairTime(int[] ranks, long cars) {
        for (long minutes = 1; ; minutes++) {                   // try every minute in turn
            long total = 0;
            for (int r : ranks) {
                long c = 0;
                while ((c + 1) * (c + 1) * r <= minutes) c++;   // count the cars up one at a time
                total += c;
            }
            if (total >= cars) return minutes;
        }
    }""")

prob(slug="sweetest-share", stage=3, title="The Fairest Share", difficulty="Hard",
 whats="Spreading Them Out maximised the smallest gap; this maximises the smallest PIECE, so the guess is a total to beat and the check is a greedy walk cutting as soon as the guess is reached.",
 f=fn("maxMinPiece", "int", ("int[]", "sweetness"), ("int", "cuts")),
 statement="""
A bar of chocolate is made of chunks of differing sweetness in a row. Making `cuts` cuts between chunks leaves `cuts + 1` consecutive pieces, and you must take the piece whose total sweetness is **least**.

Choose the cuts so that the piece you end up with is as sweet as possible, and return its total sweetness.
""", constraints=["1 <= sweetness.length <= 10^5", "1 <= sweetness[i] <= 10^4",
                  "0 <= cuts < sweetness.length"],
 hints=["Guess that every piece will total at least `g`. Walking the bar, when should you make a cut?",
        "That greedy walk tells you how many pieces of at least `g` you can make. How does that answer the guess?",
        "As `g` goes up, does the number of pieces you can make go up or down?"],
 trigger="“Maximise the smallest part” → guess the part's size and greedily count how many parts reach it.",
 examples=[([[1, 2, 3, 4, 5], 2], 4, "Cutting into 1+2+3, then 4, then 5 leaves a least piece of four, and no split does better."),
           ([[5], 0], 5, "One piece, which is the whole bar."),
           ([[1, 1, 1, 1], 1], 2, "")],
 tests=[[[1], 0], [[1, 1], 1], [[1, 1], 0], [[10000, 10000], 1], [[1, 2, 3], 2], [[3, 1, 3], 1]],
 gen=[{"seed": 8181, "count": 2, "args": [arr(100000, 1, 10000), K(50000)]},
      {"seed": 8182, "count": 1, "args": [arr(100000, 1, 10000), K(0)]},
      {"seed": 8183, "count": 1, "args": [arr(100000, 1, 1), K(50000)]},
      {"seed": 8184, "count": 1, "args": [arr(100000, 10000, 10000), K(99999)]}],
 cross=[{"seed": 1581, "count": 250, "args": [arr(10, 1, 12), I(0, 9)]},
        {"seed": 1582, "count": 150, "args": [arr(6, 1, 8), I(0, 5)]},
        {"seed": 1583, "count": 60, "args": [arr(1, 1, 5), K(0)]}],
 ref="""
    public int maxMinPiece(int[] sweetness, int cuts) {
        int lo = Integer.MAX_VALUE, total = 0;
        for (int s : sweetness) {
            lo = Math.min(lo, s);
            total += s;
        }
        int hi = total / (cuts + 1);                            // no piece can beat the fair share
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;                   // round up, or lo = mid would not move
            if (pieces(sweetness, mid) >= cuts + 1) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private int pieces(int[] sweetness, int want) {
        int made = 0, running = 0;
        for (int s : sweetness) {
            running += s;
            if (running >= want) {                              // cut here and start the next piece
                made++;
                running = 0;
            }
        }
        return made;
    }""",
 brute="""
    public int maxMinPiece(int[] sweetness, int cuts) {
        int total = 0;
        for (int s : sweetness) total += s;
        for (int want = total / (cuts + 1); want >= 0; want--) {   // try every share from the best down
            int made = 0, running = 0;
            for (int s : sweetness) {
                running += s;
                if (running >= want) {
                    made++;
                    running = 0;
                }
            }
            if (made >= cuts + 1) return want;
        }
        return 0;
    }""")

prob(slug="peak-at-index", stage=3, title="Tallest Tower at One Spot", difficulty="Medium",
 whats="How Long Can They All Run? guessed an answer and priced it; here the price of a guess is two arithmetic series, one running away from the chosen spot in each direction and flattening out at one.",
 f=fn("maxAtIndex", "int", ("int", "n"), ("int", "index"), ("long", "maxSum")),
 statement="""
A builder lays out `n` towers in a row. Every tower must be at least one block high, neighbouring towers may differ by at most one block, and no more than `maxSum` blocks may be used altogether.

Return the greatest height the tower at position `index` can have.
""", constraints=["1 <= n <= 10^9", "0 <= index < n", "n <= maxSum <= 10^9",
                  "the block counts can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["Suppose the chosen tower is `h` high. To spend as little as possible, what should its neighbours be?",
        "Going away from it, the heights fall by one each step until they reach the minimum. What is the total of a run like that?",
        "Careful: the slope may hit the minimum before it runs out of towers. What happens to the rest?"],
 trigger="“Largest value at a spot under a total” → guess the value and price the cheapest shape around it.",
 examples=[([4, 2, 6], 2, "Heights 1, 1, 2, 2 use six blocks and put two at the chosen spot."),
           ([1, 0, 5], 5, "A single tower can take everything."),
           ([3, 1, 3], 1, "Three blocks over three towers leaves each at one.")],
 tests=[[1, 0, 1], [2, 0, 2], [2, 1, 3], [1000000000, 0, 1000000000], [5, 2, 5], [3, 2, 1000000000]],
 gen=[{"seed": 8191, "count": 1, "args": [K(1000000000), K(500000000), K(1000000000)]},
      {"seed": 8192, "count": 1, "args": [K(1000000000), K(0), K(1000000000)]},
      {"seed": 8193, "count": 1, "args": [K(2), K(1), K(1000000000)]},
      {"seed": 8194, "count": 1, "args": [K(1000000000), K(999999999), K(1000000000)]}],
 # n is pinned so index stays inside it and maxSum stays at or above it
 cross=[{"seed": 1591, "count": 100, "args": [K(10), I(0, 9), I(10, 60)]},
        {"seed": 1592, "count": 100, "args": [K(5), I(0, 4), I(5, 30)]},
        {"seed": 1593, "count": 80, "args": [K(1), K(0), I(1, 20)]},
        {"seed": 1594, "count": 80, "args": [K(7), I(0, 6), I(7, 14)]}],
 ref="""
    public int maxAtIndex(int n, int index, long maxSum) {
        long lo = 1, hi = maxSum;                               // the chosen tower cannot beat the whole budget
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (blocks(mid, index) + blocks(mid, n - 1 - index) + mid <= maxSum) lo = mid;
            else hi = mid - 1;
        }
        return (int) lo;
    }

    // the cheapest total over `arms` towers running away from a tower of height `peak`
    private long blocks(long peak, long arms) {
        if (arms <= 0) return 0;
        if (peak > arms) {
            long top = peak - 1, bottom = peak - arms;          // a full slope, never reaching the minimum
            return (top + bottom) * arms / 2;
        }
        long slope = (peak - 1) * peak / 2;                     // peak - 1 down to 1,
        return slope + (arms - (peak - 1));                     // then every remaining tower sits at one
    }""",
 brute="""
    public int maxAtIndex(int n, int index, long maxSum) {
        for (long peak = maxSum; peak >= 1; peak--) {           // try every height from the largest down
            long used = peak;
            for (long step = 1; step <= index; step++) used += Math.max(1, peak - step);
            for (long step = 1; step <= n - 1 - index; step++) used += Math.max(1, peak - step);
            if (used <= maxSum) return (int) peak;
        }
        return 1;
    }""")

# ============================== Stage 4: harder searches ==============================
prob(slug="count-at-most-grid", stage=4, title="How Many Cells Are That Small?", difficulty="Medium",
 whats="Searching From the Corner walked the staircase for a yes or no; counting how many cells fall at or below a value is the same walk, banking a whole column at each step — and k-th Smallest in a Sorted Grid is this count wrapped in a search.",
 f=fn("countAtMost", "long[]", ("int[][]", "grid"), ("int[]", "queries")),
 statement="""
A seating grid lists a price for every seat, and the prices increase along each row and down each column.

For each entry of `queries`, return how many seats are priced at or below it.
""", constraints=["1 <= rows, cols <= 250", "1 <= queries.length <= 10^5",
                  "-10^9 <= grid[r][c], queries[j] <= 10^9",
                  "every row and every column of grid is in non-decreasing order"],
 hints=["Start at the bottom-left corner. What do you know about the cell you are standing on compared with the rest of its column?",
        "When that cell is cheap enough, how many cells of its column can you count at once, and where do you go next?",
        "And when it is too dear, which way do you move?"],
 trigger="“How many grid cells are at most x?” → the corner-to-corner staircase walk, counting a column at a time.",
 examples=[([[[1, 3], [2, 4]], [2, 0]], [2, 0], "Two seats are priced at 2 or below; none at 0 or below."),
           ([[[5]], [5]], [1], ""),
           ([[[1, 2], [3, 4]], [4]], [4], "")],
 tests=[[[[1]], [1]], [[[1]], [0]], [[[1, 2]], [1]], [[[1], [2]], [2]],
        [[[-1000000000, 1000000000]], [0]], [[[1, 1], [1, 1]], [1]]],
 # the staircase costs rows + cols per query, so the grid stays small while the queries stay many:
 # that keeps the reference quick and still leaves the cell-by-cell brute 6 * 10^9 cells to look at
 gen=[{"seed": 8201, "count": 2, "args": [sorted_grid(250, 250, -1000000000, 1000000000),
                                          arr(100000, -1000000000, 1000000000)]},
      {"seed": 8202, "count": 1, "args": [sorted_grid(2, 250, 1, 300000), arr(100000, 1, 300000)]},
      {"seed": 8203, "count": 1, "args": [sorted_grid(250, 2, 1, 300000), arr(100000, 1, 300000)]},
      {"seed": 8204, "count": 1, "args": [sorted_grid(200, 250, 1, 5), arr(100000, 0, 6)]}],
 cross=[{"seed": 1601, "count": 250, "args": [sorted_grid(4, 5, 1, 12), arrr(1, 8, 0, 14)]},
        {"seed": 1602, "count": 150, "args": [sorted_grid(3, 3, 1, 6), arrr(1, 6, 0, 8)]}],
 ref="""
    public long[] countAtMost(int[][] grid, int[] queries) {
        int rows = grid.length, cols = grid[0].length;
        long[] out = new long[queries.length];
        for (int q = 0; q < queries.length; q++) {
            long count = 0;
            int r = rows - 1, c = 0;                            // start in the bottom-left corner
            while (r >= 0 && c < cols) {
                if (grid[r][c] <= queries[q]) {
                    count += r + 1;                             // this column is cheap enough all the way up
                    c++;
                } else r--;
            }
            out[q] = count;
        }
        return out;
    }""",
 brute="""
    public long[] countAtMost(int[][] grid, int[] queries) {
        long[] out = new long[queries.length];
        for (int q = 0; q < queries.length; q++)
            for (int[] row : grid)                              // look at every seat for every question
                for (int price : row)
                    if (price <= queries[q]) out[q]++;
        return out;
    }""")

prob(slug="kth-pair-sum", stage=4, title="k-th Smallest Pair Total", difficulty="Medium",
 whats="k-th Smallest in a Sorted Grid searched on the value and counted what fell below it; the totals of two sorted lists form exactly such a grid, except nobody ever builds it.",
 f=fn("kthPairSum", "long", ("int[]", "a"), ("int[]", "b"), ("long", "k")),
 statement="""
Two suppliers each send a sorted price list. Pairing one item from each gives a combined price, and there is one such pair for every choice of items.

Return the `k`-th smallest combined price, counting from `1`.
""", constraints=["1 <= a.length <= 2000", "1 <= b.length <= 2000",
                  "1 <= k <= a.length * b.length",
                  "-10^9 <= a[i], b[j] <= 10^9",
                  "a and b are in non-decreasing order"],
 hints=["Rather than hunting for the answer directly, ask an easier question about a guessed total.",
        "How many pairs come to at most some value? Which earlier rung counts that quickly for two sorted lists?",
        "As the guess rises, that count never falls. What does the search land on?"],
 trigger="“k-th smallest over all pairs” → search on the total, counting pairs at or below it with two pointers.",
 examples=[([[1, 3], [2, 4], 2], 5, "The totals are 3, 5, 5 and 7, so the second smallest is 5."),
           ([[1], [1], 1], 2, ""),
           ([[1, 2], [3], 2], 5, "")],
 tests=[[[1], [1], 1], [[1, 2], [1, 2], 1], [[1, 2], [1, 2], 4], [[0, 0], [0, 0], 3],
        [[-1000000000], [-1000000000], 1], [[1, 1, 1], [1, 1, 1], 5]],
 gen=[{"seed": 8211, "count": 1, "args": [arr(2000, -1000000000, 1000000000, sorted=True),
                                          arr(2000, -1000000000, 1000000000, sorted=True), K(2000000)]},
      {"seed": 8212, "count": 1, "args": [arr(2000, 1, 1000, sorted=True), arr(2000, 1, 1000, sorted=True),
                                          K(1)]},
      {"seed": 8213, "count": 1, "args": [arr(2000, 1, 1000, sorted=True), arr(2000, 1, 1000, sorted=True),
                                          K(4000000)]},
      {"seed": 8214, "count": 1, "args": [arr(2000, 7, 7, sorted=True), arr(2000, 7, 7, sorted=True),
                                          K(123456)]}],
 # fixed lengths, so every k drawn really satisfies k <= a.length * b.length
 cross=[{"seed": 1611, "count": 250, "args": [arr(5, -9, 9, sorted=True), arr(4, -9, 9, sorted=True),
                                              I(1, 20)]},
        {"seed": 1612, "count": 150, "args": [arr(3, 1, 6, sorted=True), arr(3, 1, 6, sorted=True),
                                              I(1, 9)]}],
 ref="""
    public long kthPairSum(int[] a, int[] b, long k) {
        long lo = (long) a[0] + b[0];
        long hi = (long) a[a.length - 1] + b[b.length - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;                      // hi - lo is never negative, so this floors safely
            if (atMost(a, b, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long atMost(int[] a, int[] b, long limit) {
        long count = 0;
        int j = b.length - 1;
        for (int i = 0; i < a.length; i++) {                    // a only grows, so j never goes back up
            while (j >= 0 && (long) a[i] + b[j] > limit) j--;
            if (j < 0) break;
            count += j + 1;
        }
        return count;
    }""",
 brute="""
    public long kthPairSum(int[] a, int[] b, long k) {
        long[] all = new long[a.length * b.length];             // build every single total, then sort them
        int at = 0;
        for (int x : a)
            for (int y : b) all[at++] = (long) x + y;
        Arrays.sort(all);
        return all[(int) (k - 1)];
    }""")

prob(slug="kth-of-two-sorted", stage=4, title="k-th Smallest of Two Lists", difficulty="Medium",
 whats="The step before Median of Two Sorted Lists: the same halving across two lists at once, asking for any k rather than the middle one, and throwing away a block you have proved cannot hold the answer just as Smallest After a Rotation does.",
 f=fn("kthOfTwo", "int", ("int[]", "a"), ("int[]", "b"), ("int", "k")),
 statement="""
Two sorted waiting lists are to be merged. The clerk needs the `k`-th smallest entry across both, counting from `1`, without actually merging them.

Return that entry.
""", constraints=["1 <= a.length <= 10^5", "1 <= b.length <= 10^5",
                  "1 <= k <= a.length + b.length",
                  "-10^9 <= a[i], b[j] <= 10^9",
                  "a and b are in non-decreasing order"],
 hints=["Look at the k/2-th entry of each list. If one is smaller than the other, what does that prove about it and everything before it?",
        "So how much of one list can you discard in a single step, and what happens to k?",
        "Which cases stop the recursion — what if one list has run out, or k has come down to one?"],
 trigger="“k-th of two sorted lists in log time” → compare the k/2-th of each and drop the losing block.",
 examples=[([[1, 4], [2, 3], 3], 3, "Merged they read 1, 2, 3, 4, so the third is 3."),
           ([[5], [1], 1], 1, ""),
           ([[1, 2], [3, 4], 4], 4, "")],
 tests=[[[1], [1], 1], [[1], [1], 2], [[1, 2, 3], [4, 5, 6], 4], [[1, 1], [1, 1], 3],
        [[-1000000000], [1000000000], 1], [[2], [1, 3], 2]],
 gen=[{"seed": 8221, "count": 2, "args": [arr(100000, -1000000000, 1000000000, sorted=True),
                                          arr(100000, -1000000000, 1000000000, sorted=True), K(100000)]},
      {"seed": 8222, "count": 1, "args": [arr(100000, 1, 5, sorted=True), arr(100000, 1, 5, sorted=True),
                                          K(200000)]},
      {"seed": 8223, "count": 1, "args": [arr(100000, 1, 1000, sorted=True),
                                          arr(100000, 1, 1000, sorted=True), K(1)]}],
 # fixed lengths, so every k drawn really satisfies k <= a.length + b.length
 cross=[{"seed": 1621, "count": 250, "args": [arr(6, -9, 9, sorted=True), arr(5, -9, 9, sorted=True),
                                              I(1, 11)]},
        {"seed": 1622, "count": 150, "args": [arr(3, 1, 6, sorted=True), arr(4, 1, 6, sorted=True),
                                              I(1, 7)]}],
 ref="""
    public int kthOfTwo(int[] a, int[] b, int k) {
        int i = 0, j = 0;
        while (true) {
            if (i == a.length) return b[j + k - 1];             // one list is spent, so count on in the other
            if (j == b.length) return a[i + k - 1];
            if (k == 1) return Math.min(a[i], b[j]);
            int step = k / 2;
            int endA = Math.min(i + step, a.length) - 1;        // the step-th entry left in each list
            int endB = Math.min(j + step, b.length) - 1;
            if (a[endA] <= b[endB]) {                           // that whole block of a is too small to be the answer
                k -= endA - i + 1;
                i = endA + 1;
            } else {
                k -= endB - j + 1;
                j = endB + 1;
            }
        }
    }""",
 brute="""
    public int kthOfTwo(int[] a, int[] b, int k) {
        int[] merged = new int[a.length + b.length];            // merge the pair outright and index into it
        int i = 0, j = 0, at = 0;
        while (i < a.length || j < b.length) {
            if (j == b.length || (i < a.length && a[i] <= b[j])) merged[at++] = a[i++];
            else merged[at++] = b[j++];
        }
        return merged[k - 1];
    }""")

# ============================== Stage 5: mixed review ==============================
prob(slug="full-staircase-rows", stage=5, title="How Many Full Rows?", difficulty="Easy",
 whats="Mixed review: Whole-Number Square Root wearing a different hat — the first r rows need r(r + 1)/2 coins, so the answer is the boundary where that total passes what you have.",
 f=fn("fullRows", "long", ("long", "coins")),
 statement="""
A display is built as a staircase: the first row takes one coin, the second two, the third three, and so on. The last row may be left unfinished.

Return how many rows can be completed with `coins` coins.
""", constraints=["0 <= coins <= 10^18",
                  "the running total of the rows can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["How many coins do the first r rows need altogether?",
        "Once r rows fit, does r − 1 fit as well? What shape does that give the answers?",
        "How large can r possibly be when there are 10^18 coins, and does r(r + 1) still fit in a long?"],
 trigger="“How many rows / terms fit in a budget?” → binary search r against the running total.",
 examples=[([5], 2, "One coin and then two make three; the next row would need three more."),
           ([1], 1, ""),
           ([0], 0, "")],
 tests=[[2], [3], [6], [1000000000000000000], [999999999999999999], [10]],
 gen=[{"seed": 8231, "count": 1, "args": [K(1000000000000000000)]},
      {"seed": 8232, "count": 1, "args": [K(999999999999999999)]},
      {"seed": 8233, "count": 1, "args": [I(0, 2000000000)]},
      {"seed": 8234, "count": 1, "args": [K(0)]}],
 cross=[{"seed": 1631, "count": 250, "args": [I(0, 200)]},
        {"seed": 1632, "count": 150, "args": [I(0, 1000000000)]},
        {"seed": 1633, "count": 60, "args": [I(0, 6)]}],
 ref="""
    public long fullRows(long coins) {
        long lo = 0, hi = 2000000000L;                          // two billion rows already needs 2 * 10^18
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (mid * (mid + 1) / 2 <= coins) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }""",
 brute="""
    public long fullRows(long coins) {
        long rows = (long) Math.sqrt(2.0 * coins);              // a double gets close, then it is corrected
        while (rows > 0 && rows * (rows + 1) / 2 > coins) rows--;
        while ((rows + 1) * (rows + 2) / 2 <= coins) rows++;
        return rows;
    }""")

prob(slug="special-count", stage=5, title="The Self-Describing Count", difficulty="Easy",
 whats="Mixed review: sorting turns this into a boundary question like How Many in Range? — once the values are in order, “how many are at least x” is a single subtraction.",
 f=fn("specialCount", "int", ("int[]", "nums")),
 statement="""
A survey is called **self-describing** for a number `x` when exactly `x` of its answers are `x` or greater.

Return that `x`, or `-1` if no such number exists. At most one number can ever satisfy it.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9"],
 hints=["Does the order the answers were collected in matter?",
        "Once they are sorted, how do you tell how many are at least x without counting them one by one?",
        "As x goes up by one, how does that count move — and what does that say about where the two can meet?"],
 trigger="“Exactly x values are at least x” → sort, then find where the count crosses x.",
 examples=[([[3, 5, 0, 1]], 2, "Two answers, the 3 and the 5, are 2 or greater."),
           ([[0]], -1, "No number works."),
           ([[1]], 1, "One answer is 1 or greater.")],
 tests=[[[0]], [[1]], [[0, 0]], [[2, 2]], [[1000000000]], [[0, 4, 3, 0, 4]]],
 gen=[{"seed": 8241, "count": 2, "args": [arr(200000, 0, 1000000000)]},
      {"seed": 8242, "count": 1, "args": [arr(200000, 0, 200000)]},
      {"seed": 8243, "count": 1, "args": [arr(200000, 0, 0)]},
      {"seed": 8244, "count": 1, "args": [arr(200000, 100000, 100000)]}],
 cross=[{"seed": 1641, "count": 250, "args": [arrr(1, 12, 0, 12)]},
        {"seed": 1642, "count": 150, "args": [arrr(1, 8, 0, 4)]}],
 ref="""
    public int specialCount(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        // how many are at least x falls as x rises, so x minus that count rises: one crossing at most
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (atLeast(nums, mid) <= mid) hi = mid;
            else lo = mid + 1;
        }
        return atLeast(nums, lo) == lo ? lo : -1;
    }

    private int atLeast(int[] sorted, int x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] >= x) hi = mid;
            else lo = mid + 1;
        }
        return sorted.length - lo;
    }""",
 brute="""
    public int specialCount(int[] nums) {
        for (int x = 1; x <= nums.length; x++) {                // try every x, counting from scratch
            int atLeast = 0;
            for (int v : nums) if (v >= x) atLeast++;
            if (atLeast == x) return x;
        }
        return -1;
    }""")

prob(slug="strong-pairs", stage=5, title="Which Potions Are Strong Enough?", difficulty="Medium",
 whats="Mixed review: Where Would It Go? asked once per spell — sort the potions, work out the weakest one that still succeeds, and everything from there on counts.",
 f=fn("strongPairs", "int[]", ("int[]", "spells"), ("int[]", "potions"), ("long", "target")),
 statement="""
A workshop pairs each spell with a potion, and the pairing succeeds when the spell's strength multiplied by the potion's strength reaches at least `target`.

For each spell, return how many of the potions give a successful pairing.
""", constraints=["1 <= spells.length <= 10^5", "1 <= potions.length <= 10^5",
                  "1 <= spells[i], potions[j] <= 10^5", "1 <= target <= 10^10",
                  "the product can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["Fix one spell. What is the weakest potion that would still work with it?",
        "Once the potions are sorted, how do you find that one quickly — and how many are at or above it?",
        "Watch the rounding: a potion must reach the target, not merely come close."],
 trigger="“Count partners meeting a product threshold” → sort one side and take a boundary per query.",
 examples=[([[1, 2], [3, 4], 6], [0, 2], "The 1 reaches 6 with neither potion; the 2 reaches it with both."),
           ([[5], [2], 10], [1], ""),
           ([[1], [1], 2], [0], "")],
 tests=[[[1], [1], 1], [[1], [1], 2], [[100000], [100000], 10000000000], [[1, 1], [1, 1], 1],
        [[2, 3], [2, 3], 6], [[1], [1, 2, 3], 2]],
 gen=[{"seed": 8251, "count": 2, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000), K(5000000000)]},
      {"seed": 8252, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000), K(1)]},
      {"seed": 8253, "count": 1, "args": [arr(100000, 1, 100000), arr(100000, 1, 100000),
                                          K(10000000000)]},
      {"seed": 8254, "count": 1, "args": [arr(100000, 1, 10), arr(100000, 1, 10), K(50)]}],
 cross=[{"seed": 1651, "count": 250, "args": [arrr(1, 8, 1, 12), arrr(1, 8, 1, 12), I(1, 60)]},
        {"seed": 1652, "count": 150, "args": [arrr(1, 5, 1, 6), arrr(1, 5, 1, 6), I(1, 20)]}],
 ref="""
    public int[] strongPairs(int[] spells, int[] potions, long target) {
        Arrays.sort(potions);
        int m = potions.length;
        int[] out = new int[spells.length];
        for (int s = 0; s < spells.length; s++) {
            // the weakest potion that still reaches the target, rounding UP so it really does reach it
            long need = (target + spells[s] - 1) / spells[s];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (potions[mid] >= need) hi = mid;
                else lo = mid + 1;
            }
            out[s] = m - lo;
        }
        return out;
    }""",
 brute="""
    public int[] strongPairs(int[] spells, int[] potions, long target) {
        int[] out = new int[spells.length];
        for (int s = 0; s < spells.length; s++)
            for (int p : potions)                               // try every potion against every spell
                if ((long) spells[s] * p >= target) out[s]++;
        return out;
    }""")

prob(slug="budget-picks", stage=5, title="How Much Fits the Budget?", difficulty="Easy",
 whats="Mixed review: taking the cheapest items first makes the running totals increase, so each budget becomes one boundary lookup, exactly as in How Many in Range?.",
 f=fn("maxPicks", "int[]", ("int[]", "nums"), ("long[]", "budgets")),
 statement="""
A shopper may buy any selection of the items on offer, in any combination, and wants as many items as possible without going over budget.

For each entry of `budgets`, return the largest number of items whose prices add up to at most that budget.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= budgets.length <= 10^5",
                  "1 <= nums[i] <= 10^4", "0 <= budgets[j] <= 10^9",
                  "the running totals can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["To get as many items as possible for a budget, which ones would you take?",
        "Once they are in that order, what single table lets you price any number of items at once?",
        "That table only ever increases. What does that let you do for each budget?"],
 trigger="“Most items within a budget, many budgets” → sort, build running totals, then one boundary per budget.",
 examples=[([[2, 3, 4], [4, 9]], [1, 3], "Four buys the 2 alone; nine buys everything."),
           ([[5], [1]], [0], "Nothing is affordable."),
           ([[1, 1], [2]], [2], "")],
 tests=[[[1], [0]], [[1], [1]], [[1, 1, 1], [2]], [[10000, 10000], [10000]],
        [[1, 2, 3], [1000000000]], [[3, 1, 2], [3]]],
 gen=[{"seed": 8261, "count": 2, "args": [arr(200000, 1, 10000), arr(100000, 0, 1000000000)]},
      {"seed": 8262, "count": 1, "args": [arr(200000, 1, 1), arr(100000, 0, 1000000000)]},
      {"seed": 8263, "count": 1, "args": [arr(200000, 10000, 10000), arr(100000, 0, 10000)]},
      {"seed": 8264, "count": 1, "args": [arr(200000, 1, 10000), arr(100000, 0, 0)]}],
 cross=[{"seed": 1661, "count": 250, "args": [arrr(1, 10, 1, 9), arrr(1, 8, 0, 30)]},
        {"seed": 1662, "count": 150, "args": [arrr(1, 6, 1, 5), arrr(1, 6, 0, 15)]}],
 ref="""
    public int[] maxPicks(int[] nums, long[] budgets) {
        Arrays.sort(nums);                                       // cheapest first buys the most items
        long[] running = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) running[i + 1] = running[i] + nums[i];
        int[] out = new int[budgets.length];
        for (int q = 0; q < budgets.length; q++) {
            int lo = 0, hi = nums.length;
            while (lo < hi) {                                    // the most items whose total still fits
                int mid = lo + (hi - lo + 1) / 2;
                if (running[mid] <= budgets[q]) lo = mid;
                else hi = mid - 1;
            }
            out[q] = lo;
        }
        return out;
    }""",
 brute="""
    public int[] maxPicks(int[] nums, long[] budgets) {
        Arrays.sort(nums);
        int[] out = new int[budgets.length];
        for (int q = 0; q < budgets.length; q++) {
            long spent = 0;
            for (int price : nums) {                             // add the items up again for every budget
                if (spent + price > budgets[q]) break;
                spent += price;
                out[q]++;
            }
        }
        return out;
    }""")


# ---------------------------------------------------------------- writing and renumbering
# Matched and rewritten on BYTES: the existing problem.json files use CRLF, and a text-mode round trip
# would quietly rewrite every line ending in the file instead of just this one number.
ORDER_LINE = re.compile(rb'^( "order": )\d+(,\r?)$', re.M)

def write_new(d, p, order):
    meta = {"slug": p["slug"], "topic": "binary-search", "stage": p["stage"], "order": order,
            "title": p["title"], "difficulty": p["difficulty"], "whatsNew": p["whats"], "function": p["f"],
            "timeLimitMs": p.get("tl", 1000), "hints": p["hints"], "trigger": p["trigger"]}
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

def set_order(path, order):
    """Rewrite only the order line of an existing problem.json, leaving every other byte alone."""
    with open(path, "rb") as f:
        text = f.read()
    fixed, found = ORDER_LINE.subn(rb'\g<1>%d\g<2>' % order, text, count=1)
    if found != 1:
        raise SystemExit("could not find the order line in " + path)
    if fixed != text:
        with open(path, "wb") as f:
            f.write(fixed)

def main():
    existing = {}                                            # slug -> current directory name, whatever its number
    for name in os.listdir(ROOT):
        if os.path.isfile(os.path.join(ROOT, name, "problem.json")):
            existing[name.split("-", 1)[1]] = name

    plan = []
    order = 0
    for stage, slugs in BOOK:
        for slug in slugs:
            order += 1
            plan.append((order, stage, slug))

    wanted = {slug for _, _, slug in plan}
    if set(existing) - wanted:
        raise SystemExit("existing problems missing from BOOK: " + ", ".join(sorted(set(existing) - wanted)))
    for _, _, slug in plan:
        if slug not in existing and slug not in NEW:
            raise SystemExit("no source for new problem " + slug)

    # Park every existing directory under a temporary name first, so renaming can never collide.
    for slug, name in existing.items():
        os.rename(os.path.join(ROOT, name), os.path.join(ROOT, "__moving__" + slug))

    written = 0
    for order, stage, slug in plan:
        target = os.path.join(ROOT, "%02d-%s" % (order, slug))
        if slug in existing:
            os.rename(os.path.join(ROOT, "__moving__" + slug), target)
        else:
            os.makedirs(target, exist_ok=True)
        if slug in NEW:
            # a rung this script owns: always rewritten, so re-running picks up every edit made here
            write_new(target, NEW[slug], order)
            written += 1
        else:
            # a rung the original book owns: the order line is the only thing allowed to change
            set_order(os.path.join(target, "problem.json"), order)
    print("%d problems: %d left alone bar their order, %d written by this script"
          % (len(plan), len(plan) - written, written))

if __name__ == "__main__":
    main()
