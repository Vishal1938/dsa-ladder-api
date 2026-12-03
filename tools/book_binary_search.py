"""Authoring source for the Binary Search problem book.
Run:  python3 tools/book_binary_search.py   -> writes problems/binary-search/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs,
and `JudgeCli judge <slug> submit < Brute.java` must *reject* the brute force wherever the log-time search is the lesson.
Several early rungs take 10^5 queries on purpose: one lookup is cheap even for a linear scan, but 10^5 of them are not.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "binary-search")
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

def S(n, alpha, **opt):
    return {"kind": "string", "n": n, "alphabet": alpha, **opt}

def rotated(n, lo, hi, distinct=True):
    return {"kind": "rotatedSorted", "n": n, "min": lo, "max": hi, "distinct": distinct}

def rotated_r(nmin, nmax, lo, hi, distinct=True):
    return {"kind": "rotatedSorted", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, "distinct": distinct}

def pairs_single(pairs, lo, hi):
    return {"kind": "pairsWithSingle", "pairs": pairs, "min": lo, "max": hi}

def mountain(n, lo, hi):
    return {"kind": "mountain", "n": n, "min": lo, "max": hi}

def mountain_r(nmin, nmax, lo, hi):
    return {"kind": "mountain", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi}

def sorted_matrix(rows, cols, lo, hi):
    return {"kind": "sortedMatrix", "rows": rows, "cols": cols, "min": lo, "max": hi}

def sorted_grid(rows, cols, lo, hi, descending=False):
    s = {"kind": "sortedGrid", "rows": rows, "cols": cols, "min": lo, "max": hi}
    if descending:
        s["descending"] = True
    return s

def sorted_pairs(q, lo, hi):
    return {"kind": "sortedPairs", "q": q, "min": lo, "max": hi}

# ============================== Stage 1: classic search ==============================
prob(slug="find-many", stage=0, title="Many Lookups in a Sorted List", difficulty="Easy",
 whats="Halve the range at every step: keep one index that is too low and one that is too high, and close the gap.",
 f=fn("findAll", "int[]", ("int[]", "sorted"), ("int[]", "targets")),
 statement="""
A library catalogue is kept sorted by shelf code, and a stock-take asks about thousands of codes one after another.

For every value in `targets`, return the index where it sits in `sorted`, or `-1` if it is not there. The values of `sorted` are all different and in increasing order.
""", constraints=["1 <= sorted.length <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= sorted[i], targets[j] <= 10^9", "sorted is strictly increasing"],
 hints=["Looking at one value in the middle of the list tells you something about every other value. What?",
        "Keep two indexes, one you know is not past the answer and one you know is. What should the loop do to them?",
        "Scanning the list costs one pass per lookup. With 100,000 lookups, how many passes is that?"],
 trigger="“Many lookups in sorted data” → binary search each one instead of scanning.",
 examples=[([[1,3,5,7,9],[3,4,9]],[1,-1,4],"3 sits at index 1, 4 is absent, and 9 is the last entry."),
           ([[2],[2,1]],[0,-1],""),
           ([[-5,0,5],[-5]],[0],"")],
 tests=[[[1],[1]],[[1],[0]],[[1,2],[2]],[[-1000000000,1000000000],[1000000000]],[[1,3,5],[0,2,4,6]],[[1,2,3,4],[1,4]]],
 gen=[{"seed":1101,"count":2,"args":[arr(100000,1,200000,distinct=True,sorted=True),arr(100000,1,200000)]},
      {"seed":1102,"count":1,"args":[arr(100000,1,1000000000,distinct=True,sorted=True),arr(100000,1,1000000000)]}],
 cross=[{"seed":101,"count":250,"args":[arrr(1,10,1,20,distinct=True,sorted=True),arrr(1,8,1,20)]},
        {"seed":102,"count":150,"args":[arrr(1,6,1,8,distinct=True,sorted=True),arrr(1,6,1,8)]}],
 ref="""
    public int[] findAll(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) out[q] = search(sorted, targets[q]);
        return out;
    }

    private int search(int[] sorted, int target) {
        int lo = 0, hi = sorted.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] == target) return mid;
            if (sorted[mid] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }""",
 brute="""
    public int[] findAll(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            out[q] = -1;
            for (int i = 0; i < sorted.length; i++)
                if (sorted[i] == targets[q]) { out[q] = i; break; }
        }
        return out;
    }""")

prob(slug="insert-positions", stage=0, title="Where Would It Go?", difficulty="Easy",
 whats="When the loop ends, the low index is the first position holding a value at least as large as the target, which is exactly where it belongs.",
 f=fn("insertPositions", "int[]", ("int[]", "sorted"), ("int[]", "targets")),
 statement="""
A filing clerk has a sorted drawer of reference numbers and a pile of new cards to file. For each card they need the position it should be inserted at, counting from the front.

For every value in `targets`, return the number of entries of `sorted` that are **strictly smaller** than it. That is the index it would occupy. Values in `sorted` may repeat, and a value already present belongs at the position of its first copy.
""", constraints=["1 <= sorted.length <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= sorted[i], targets[j] <= 10^9", "sorted is in non-decreasing order"],
 hints=["The target may not be in the list at all, so what should the loop be looking for instead of an exact match?",
        "Try shrinking the range to the positions that could still be the answer, and see what is left when it is empty.",
        "If the target is larger than everything, what should come out?"],
 trigger="“Where does this value belong in sorted data?” → the lower-bound search.",
 examples=[([[1,3,5],[0,3,6]],[0,1,3],"0 goes at the front, 3 is already at index 1, and 6 goes after everything."),
           ([[2,2,2],[2]],[0],"The first copy of 2 is at index 0."),
           ([[1],[5]],[1],"")],
 tests=[[[1],[1]],[[1],[0]],[[1],[2]],[[5,5],[5]],[[1,2,3],[2]],[[-1,-1,0],[-1,0,1]]],
 gen=[{"seed":1201,"count":2,"args":[arr(100000,1,2000,sorted=True),arr(100000,1,2000)]},
      {"seed":1202,"count":1,"args":[arr(100000,-1000000000,1000000000,sorted=True),arr(100000,-1000000000,1000000000)]}],
 cross=[{"seed":111,"count":250,"args":[arrr(1,10,1,8,sorted=True),arrr(1,8,1,10)]},
        {"seed":112,"count":150,"args":[arrr(1,6,-3,3,sorted=True),arrr(1,6,-4,4)]}],
 ref="""
    public int[] insertPositions(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) out[q] = lowerBound(sorted, targets[q]);
        return out;
    }

    /** First index whose value is >= target, or sorted.length if there is none. */
    private int lowerBound(int[] sorted, int target) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }""",
 brute="""
    public int[] insertPositions(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            int smaller = 0;
            for (int x : sorted) if (x < targets[q]) smaller++;
            out[q] = smaller;
        }
        return out;
    }""")

prob(slug="integer-sqrt", stage=0, title="Whole-Number Square Root", difficulty="Easy",
 whats="Search the ANSWER space instead of a list: the answer is the largest number whose square still fits under x.",
 f=fn("floorSqrt", "long", ("long", "x")),
 statement="""
A tiler wants the largest square arrangement of tiles that can be cut from a stock of `x` tiles, and only whole rows count.

Return the largest whole number `m` with `m * m <= x`.
""", constraints=["0 <= x <= 10^18"],
 hints=["There is no list to search here. What range could the answer possibly lie in?",
        "If m times m is too big, what does that tell you about every number larger than m?",
        "With x up to a billion billion, m times m can overflow a 64-bit integer. How could you compare m against x without multiplying?"],
 trigger="“Largest value whose test still passes” → binary search the answer, not an index.",
 examples=[([24],4,"4 times 4 is 16, which fits, but 5 times 5 is 25, which does not."),
           ([1000000000000000000],1000000000,"Exactly a billion squared."),
           ([0],0,"")],
 tests=[[1],[2],[3],[4],[8],[999999999999999999]],
 gen=[{"seed":1301,"count":1,"args":[K(1000000000000000000)]},
      {"seed":1302,"count":1,"args":[K(999999999999999999)]},
      {"seed":1303,"count":1,"args":[K(750000000000000000)]},
      {"seed":1304,"count":1,"args":[K(499999999999999999)]}],
 cross=[{"seed":121,"count":250,"args":[I(0,1000000)]},
        {"seed":122,"count":150,"args":[I(0,2000000000)]}],
 ref="""
    public long floorSqrt(long x) {
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;      // round up, because we want the largest that works
            if (mid <= x / mid) lo = mid;           // the same test as mid * mid <= x, without overflowing
            else hi = mid - 1;
        }
        return lo;
    }""",
 brute="""
    public long floorSqrt(long x) {
        long m = 0;
        while (m + 1 <= x / (m + 1)) m++;           // step up one at a time
        return m;
    }""")

prob(slug="perfect-square", stage=0, title="Is It a Perfect Square?", difficulty="Easy",
 whats="The same search over the answer space, finished with one exact test instead of a largest-that-fits answer.",
 f=fn("isPerfectSquare", "boolean", ("long", "x")),
 statement="""
A warehouse can only accept a delivery if the crates form an exact square, with no crate left over.

Return `true` if `x` is the square of some whole number. Zero counts, because it is zero squared.
""", constraints=["0 <= x <= 10^18"],
 hints=["Which range must the root lie in, if there is one?",
        "You can find the largest number whose square fits under x. How does that answer the question?",
        "Squaring a number near a billion overflows a 64-bit integer. Can you compare without multiplying?"],
 trigger="“Is this an exact power / square?” → search the root, then test it once.",
 examples=[([49],True,"7 times 7."),
           ([50],False,""),
           ([0],True,"Zero is zero squared.")],
 tests=[[1],[2],[3],[4],[1000000000000000000],[999999999999999999]],
 gen=[{"seed":1401,"count":1,"args":[K(1000000000000000000)]},
      {"seed":1402,"count":1,"args":[K(999999999999999999)]},
      {"seed":1403,"count":1,"args":[K(999999998000000001)]},
      {"seed":1404,"count":1,"args":[K(612345678901234567)]}],
 cross=[{"seed":131,"count":250,"args":[I(0,10000)]},
        {"seed":132,"count":150,"args":[I(0,2000000000)]}],
 ref="""
    public boolean isPerfectSquare(long x) {
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            if (mid <= x / mid) lo = mid;
            else hi = mid - 1;
        }
        return lo * lo == x;                        // lo is at most 10^9, so this cannot overflow
    }""",
 brute="""
    public boolean isPerfectSquare(long x) {
        for (long m = 0; m == 0 || m <= x / m; m++)   // step up until m * m would pass x
            if (m * m == x) return true;
        return false;
    }""")

# ============================== Stage 2: finding boundaries ==============================
prob(slug="first-and-last", stage=1, title="First and Last Position", difficulty="Medium",
 whats="Two boundary searches answer it: the first index reaching the value, and the first index past it.",
 f=fn("firstAndLast", "int[][]", ("int[]", "sorted"), ("int[]", "targets")),
 statement="""
A sorted log of measurements can hold the same reading many times in a row, and an auditor needs the exact span each reading occupies.

For every value in `targets`, return `[first, last]`, the lowest and highest index of `sorted` holding that value, or `[-1, -1]` if it never appears.
""", constraints=["1 <= sorted.length <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= sorted[i], targets[j] <= 10^9", "sorted is in non-decreasing order"],
 hints=["Finding one copy of the value is not enough. What two boundaries are you really after?",
        "Can you reuse the same search by looking for the first index at or past the value, and then the first index strictly past it?",
        "If the two boundaries come out equal, what does that say about the value?"],
 trigger="“Span of equal values in sorted data” → lower bound and upper bound.",
 examples=[([[1,2,2,2,5],[2,1,4]],[[1,3],[0,0],[-1,-1]],"The 2s run from index 1 to 3, the single 1 is at 0, and 4 is absent."),
           ([[7,7],[7]],[[0,1]],""),
           ([[1],[2]],[[-1,-1]],"")],
 tests=[[[1],[1]],[[1,1,1],[1]],[[1,2],[0,3]],[[5,5,6],[5,6]],[[-1,-1],[-1]],[[1,2,3],[2]]],
 gen=[{"seed":1501,"count":2,"args":[arr(100000,1,2000,sorted=True),arr(100000,1,2000)]},
      {"seed":1502,"count":1,"args":[arr(100000,1,5,sorted=True),arr(100000,1,5)]}],
 cross=[{"seed":141,"count":250,"args":[arrr(1,10,1,6,sorted=True),arrr(1,8,1,8)]},
        {"seed":142,"count":150,"args":[arrr(1,8,1,3,sorted=True),arrr(1,6,1,4)]}],
 ref="""
    public int[][] firstAndLast(int[] sorted, int[] targets) {
        int[][] out = new int[targets.length][];
        for (int q = 0; q < targets.length; q++) {
            int first = lowerBound(sorted, targets[q]);
            int past = lowerBound(sorted, targets[q] + 1);
            out[q] = first < past ? new int[]{first, past - 1} : new int[]{-1, -1};
        }
        return out;
    }

    private int lowerBound(int[] sorted, long target) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }""",
 brute="""
    public int[][] firstAndLast(int[] sorted, int[] targets) {
        int[][] out = new int[targets.length][];
        for (int q = 0; q < targets.length; q++) {
            int first = -1, last = -1;
            for (int i = 0; i < sorted.length; i++)
                if (sorted[i] == targets[q]) {
                    if (first < 0) first = i;
                    last = i;
                }
            out[q] = new int[]{first, last};
        }
        return out;
    }""")

prob(slug="count-between", stage=1, title="How Many in Range?", difficulty="Medium",
 whats="A count is the gap between two boundaries: everything below the top end minus everything below the bottom end.",
 f=fn("countBetween", "int[]", ("int[]", "sorted"), ("int[][]", "queries")),
 statement="""
A weather station keeps its readings sorted, and a report asks how many readings fall inside each of many temperature bands.

Each query is `[lo, hi]` with `lo <= hi`. For every query, return how many values of `sorted` satisfy `lo <= value <= hi`.
""", constraints=["1 <= sorted.length <= 10^5", "1 <= queries.length <= 10^5",
                  "-10^9 <= sorted[i] <= 10^9", "-10^9 <= lo <= hi <= 10^9",
                  "sorted is in non-decreasing order"],
 hints=["If you knew how many values are below some bound, could you answer the query from two such numbers?",
        "Which two bounds do you need, and should each one be strict or not?",
        "Scanning the list once per band costs a pass each time. How many bands are there?"],
 trigger="“How many values fall in this range?” → upper bound minus lower bound.",
 examples=[([[1,2,2,5,8],[[2,5],[0,1],[9,10]]],[3,1,0],"The band 2 to 5 holds 2, 2 and 5; the band 0 to 1 holds only the 1; nothing reaches 9."),
           ([[1],[[1,1]]],[1],""),
           ([[4,4],[[1,3]]],[0],"")],
 tests=[[[1],[[2,3]]],[[1,1,1],[[1,1]]],[[1,2,3],[[1,3]]],[[-5,0,5],[[-5,0]]],[[2,4],[[3,3]]],[[1,2,3],[[-10,10],[2,2]]]],
 gen=[{"seed":1601,"count":2,"args":[arr(100000,1,200000,sorted=True),sorted_pairs(100000,1,200000)]},
      {"seed":1602,"count":1,"args":[arr(100000,-1000000000,1000000000,sorted=True),sorted_pairs(100000,-1000000000,1000000000)]}],
 cross=[{"seed":151,"count":250,"args":[arrr(1,10,1,10,sorted=True),sorted_pairs(4,1,10)]},
        {"seed":152,"count":150,"args":[arrr(1,8,-4,4,sorted=True),sorted_pairs(3,-5,5)]}],
 ref="""
    public int[] countBetween(int[] sorted, int[][] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++)
            out[q] = lowerBound(sorted, (long) queries[q][1] + 1) - lowerBound(sorted, queries[q][0]);
        return out;
    }

    private int lowerBound(int[] sorted, long bound) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < bound) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }""",
 brute="""
    public int[] countBetween(int[] sorted, int[][] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int inside = 0;
            for (int x : sorted) if (x >= queries[q][0] && x <= queries[q][1]) inside++;
            out[q] = inside;
        }
        return out;
    }""")

prob(slug="next-letter", stage=1, title="Next Letter Round the Dial", difficulty="Easy",
 whats="A boundary search that wraps: if nothing is strictly greater, the answer is the very first entry.",
 f=fn("nextLetter", "char", ("char[]", "letters"), ("char", "target")),
 statement="""
A combination dial carries letters in alphabetical order, repeats included, and turning it one notch moves to the next letter that is strictly later in the alphabet. Past the last letter the dial wraps round to the first.

Return the first letter of `letters` that is strictly greater than `target`, or `letters[0]` if there is none.
""", constraints=["1 <= letters.length <= 10^5", "letters holds lowercase English letters in non-decreasing order",
                  "target is a lowercase English letter"],
 hints=["Strictly greater, not greater-or-equal. Which boundary is that?",
        "What should the search return when the target is at least as large as every letter on the dial?"],
 trigger="“First entry strictly past a value, wrapping round” → upper bound, falling back to index 0.",
 examples=[([["c","f","j"],"c"],"f","The next letter after c is f."),
           ([["c","f","j"],"j"],"c","Nothing is later than j, so the dial wraps to the first letter."),
           ([["a","a","b"],"a"],"b","")],
 tests=[[["a"],"a"],[["a","b"],"a"],[["a","b"],"b"],[["x","x","y","y"],"x"],[["a","c"],"b"],[["z"],"a"]],
 gen=[{"seed":1701,"count":2,"args":[S(100000,"abcdefghijklmnopqrstuvwxyz",sorted=True),K("m")]},
      {"seed":1702,"count":1,"args":[S(100000,"abc",sorted=True),K("c")]},
      {"seed":1703,"count":1,"args":[S(100000,"xyz",sorted=True),K("a")]}],
 cross=[{"seed":161,"count":250,"args":[S(8,"abcd",sorted=True),K("b")]},
        {"seed":162,"count":150,"args":[S(5,"ab",sorted=True),K("a")]},
        {"seed":163,"count":100,"args":[S(3,"abc",sorted=True),K("c")]}],
 ref="""
    public char nextLetter(char[] letters, char target) {
        int lo = 0, hi = letters.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid;
        }
        return lo == letters.length ? letters[0] : letters[lo];
    }""",
 brute="""
    public char nextLetter(char[] letters, char target) {
        for (char c : letters) if (c > target) return c;
        return letters[0];
    }""")

prob(slug="count-negatives-grid", stage=1, title="Count the Negatives", difficulty="Easy",
 whats="Both directions fall, so the boundary between non-negative and negative is a staircase you can walk once.",
 f=fn("countNegatives", "int", ("int[][]", "grid")),
 statement="""
A survey grid records ground height relative to sea level, and the readings fall as you move right along a row and fall as you move down a column.

Count how many entries of `grid` are strictly below zero.
""", constraints=["1 <= rows, cols <= 1000", "-10^9 <= grid[r][c] <= 10^9",
                  "every row is non-increasing from left to right",
                  "every column is non-increasing from top to bottom"],
 hints=["Within one row, where do the negative values sit?",
        "Moving to the next row down, can the boundary between non-negative and negative ever move to the right?",
        "So how many steps does the boundary take in total across the whole grid?"],
 trigger="“Sorted both ways, count values past a bound” → walk the boundary once like a staircase.",
 examples=[([[[3,2,-1],[1,-1,-2],[-1,-2,-3]]],6,"One negative in the first row, two in the second, three in the third."),
           ([[[1,1],[1,1]]],0,""),
           ([[[-1]]],1,"")],
 tests=[[[[0]]],[[[-1]]],[[[5,-5]]],[[[1],[-1]]],[[[0,0],[0,-1]]],[[[-1,-1],[-1,-1]]]],
 gen=[{"seed":1801,"count":2,"args":[sorted_grid(1000,1000,-1000,1000,descending=True)]},
      {"seed":1802,"count":1,"args":[sorted_grid(1000,1000,1,1000,descending=True)]},
      {"seed":1803,"count":1,"args":[sorted_grid(1000,1000,-1000,-1,descending=True)]}],
 cross=[{"seed":171,"count":250,"args":[sorted_grid(4,5,-5,5,descending=True)]},
        {"seed":172,"count":150,"args":[sorted_grid(3,3,-2,2,descending=True)]}],
 ref="""
    public int countNegatives(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int count = 0, boundary = cols - 1;         // last column still holding a non-negative value
        for (int r = 0; r < rows; r++) {
            while (boundary >= 0 && grid[r][boundary] < 0) boundary--;
            count += cols - 1 - boundary;
        }
        return count;
    }""",
 brute="""
    public int countNegatives(int[][] grid) {
        int count = 0;
        for (int[] row : grid)
            for (int x : row) if (x < 0) count++;
        return count;
    }""")

# ============================== Stage 3: hidden order ==============================
prob(slug="mountain-peak", stage=2, title="Top of the Mountain", difficulty="Easy",
 whats="There is no sorted order, only a direction: comparing a value with its right neighbour tells you which way is up.",
 f=fn("peakIndex", "int", ("int[]", "mountain")),
 statement="""
A cable car records its altitude at equally spaced points along a route that climbs steadily to a single summit and then descends steadily.

Return the index of the summit, the one position whose value is larger than both of its neighbours.
""", constraints=["3 <= mountain.length <= 10^5", "-10^9 <= mountain[i] <= 10^9",
                  "the values strictly increase up to the summit and strictly decrease after it",
                  "the summit is neither the first nor the last position"],
 hints=["Pick any position and compare it with the one to its right. What have you learnt?",
        "If the value is still rising at that position, which side of it can the summit possibly be on?",
        "Can you ever need to look at a position you have already ruled out?"],
 trigger="“Rises then falls, find the turning point” → compare the middle with its neighbour and move uphill.",
 examples=[([[1,4,9,5,2]],2,"9 is the summit, at index 2."),
           ([[0,5,1]],1,""),
           ([[1,2,3,1]],2,"")],
 tests=[[[1,2,1]],[[1,3,2]],[[0,1,0]],[[1,2,3,4,1]],[[5,10,9,8,7]],[[1,2,3,2,1]]],
 gen=[{"seed":1901,"count":2,"args":[mountain(100000,-1000000000,1000000000)]},
      {"seed":1902,"count":1,"args":[mountain(100000,1,200000)]}],
 cross=[{"seed":181,"count":250,"args":[mountain_r(3,10,1,30)]},
        {"seed":182,"count":150,"args":[mountain_r(3,6,-9,9)]}],
 ref="""
    public int peakIndex(int[] mountain) {
        int lo = 0, hi = mountain.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (mountain[mid] < mountain[mid + 1]) lo = mid + 1;   // still climbing
            else hi = mid;
        }
        return lo;
    }""",
 brute="""
    public int peakIndex(int[] mountain) {
        int best = 0;
        for (int i = 0; i < mountain.length; i++) if (mountain[i] > mountain[best]) best = i;
        return best;
    }""")

prob(slug="rotated-minimum", stage=2, title="Smallest After a Rotation", difficulty="Medium",
 whats="Comparing the middle with the right end says which half is in order, and the smallest value hides in the half that is not.",
 f=fn("rotatedMin", "int", ("int[]", "nums")),
 statement="""
A conveyor of numbered parts was loaded in increasing order, then the whole loop was turned by some amount, so the sequence now starts somewhere in the middle and wraps round once.

Return the smallest value in `nums`. All values are different.
""", constraints=["1 <= nums.length <= 10^5", "-10^9 <= nums[i] <= 10^9",
                  "nums is a strictly increasing sequence rotated by some amount (possibly not at all)",
                  "the values are all different"],
 hints=["Compare the middle value with the last value. What does it mean when the middle is the larger of the two?",
        "One of the two halves is still in increasing order. Can the smallest value be inside that half?",
        "What happens when the sequence was not rotated at all?"],
 trigger="“Sorted then rotated” → compare the middle with an end to find the half that is still in order.",
 examples=[([[4,5,6,1,2,3]],1,"The sequence turns over between 6 and 1."),
           ([[1,2,3]],1,"Nothing was rotated."),
           ([[2,1]],1,"")],
 tests=[[[1]],[[2,1]],[[1,2]],[[3,4,5,1,2]],[[-5,-4,-3]],[[5,1,2,3,4]]],
 gen=[{"seed":2001,"count":2,"args":[rotated(100000,-1000000000,1000000000)]},
      {"seed":2002,"count":1,"args":[rotated(100000,1,200000)]}],
 cross=[{"seed":191,"count":250,"args":[rotated_r(1,10,1,30)]},
        {"seed":192,"count":150,"args":[rotated_r(1,6,-9,9)]}],
 ref="""
    public int rotatedMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;   // the turn is to the right of mid
            else hi = mid;
        }
        return nums[lo];
    }""",
 brute="""
    public int rotatedMin(int[] nums) {
        int best = nums[0];
        for (int x : nums) best = Math.min(best, x);
        return best;
    }""")

prob(slug="rotated-search-many", stage=2, title="Searching a Rotated List", difficulty="Medium",
 whats="At every step one half is in order, so check whether the target lies inside that half and go there or to the other one.",
 f=fn("rotatedSearchAll", "int[]", ("int[]", "nums"), ("int[]", "targets")),
 statement="""
The same rotated conveyor as before, but now a scanner asks about thousands of part numbers.

For every value in `targets`, return the index where it sits in `nums`, or `-1` if it is not there. All values of `nums` are different.
""", constraints=["1 <= nums.length <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= nums[i], targets[j] <= 10^9",
                  "nums is a strictly increasing sequence rotated by some amount",
                  "the values of nums are all different"],
 hints=["Split at the middle. How can you tell which of the two halves has no turn inside it?",
        "Once you know a half is in order, how do you check whether the target could be in it?",
        "One lookup by scanning costs a whole pass. How many passes would 100,000 lookups be?"],
 trigger="“Search a sorted-then-rotated list” → find the ordered half, then decide which side to keep.",
 examples=[([[6,7,1,2,3],[1,7,4]],[2,1,-1],"1 sits at index 2, 7 at index 1, and 4 is absent."),
           ([[1],[1]],[0],""),
           ([[3,1],[1]],[1],"")],
 tests=[[[1],[2]],[[2,1],[2]],[[1,2,3],[3]],[[3,1,2],[2]],[[5,6,1,2,3],[6,3]],[[1,2],[1,2]]],
 gen=[{"seed":2101,"count":2,"args":[rotated(100000,1,200000),arr(100000,1,200000)]},
      {"seed":2102,"count":1,"args":[rotated(100000,1,1000000000),arr(100000,1,1000000000)]}],
 cross=[{"seed":201,"count":250,"args":[rotated_r(1,10,1,20),arrr(1,8,1,20)]},
        {"seed":202,"count":150,"args":[rotated_r(1,6,1,8),arrr(1,6,1,8)]}],
 ref="""
    public int[] rotatedSearchAll(int[] nums, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) out[q] = search(nums, targets[q]);
        return out;
    }

    private int search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) return mid;
            if (nums[lo] <= nums[mid]) {                      // the left half is in order
                if (target >= nums[lo] && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {                                          // the right half is in order
                if (target > nums[mid] && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return -1;
    }""",
 brute="""
    public int[] rotatedSearchAll(int[] nums, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            out[q] = -1;
            for (int i = 0; i < nums.length; i++)
                if (nums[i] == targets[q]) { out[q] = i; break; }
        }
        return out;
    }""")

prob(slug="rotated-contains-dups", stage=2, title="Rotated, With Repeats", difficulty="Medium",
 whats="Repeats can make both ends look equal to the middle, and then neither half is known to be in order, so you have to give up one position at each end.",
 f=fn("rotatedContains", "boolean", ("int[]", "nums"), ("int", "target")),
 statement="""
The rotated conveyor again, except part numbers may now repeat.

Return `true` if `target` appears anywhere in `nums`.
""", constraints=["1 <= nums.length <= 10^5", "-10^9 <= nums[i], target <= 10^9",
                  "nums is a non-decreasing sequence rotated by some amount",
                  "values may repeat"],
 hints=["The previous rung decided which half was in order by comparing the first value with the middle one. When can that comparison no longer tell you anything?",
        "If the first, middle and last values are all equal, what little progress can you still safely make?",
        "Can this search still promise log-time behaviour on every input?"],
 trigger="“Rotated list with repeats” → the same split, but step both ends inwards when the ends tie with the middle.",
 examples=[([[2,2,2,3,1,2],3],True,"The 3 sits just before the turn."),
           ([[1,1,1,1],2],False,""),
           ([[3,1,1],1],True,"")],
 tests=[[[1],1],[[1],2],[[1,1],1],[[2,2,2,2,2],1],[[1,0,1,1,1],0],[[1,1,1,2,1],2]],
 gen=[{"seed":2201,"count":2,"args":[rotated(100000,1,3,distinct=False),I(1,4)]},
      {"seed":2202,"count":1,"args":[rotated(100000,1,1,distinct=False),K(2)]},
      {"seed":2203,"count":1,"args":[rotated(100000,1,200000,distinct=False),I(1,200000)]}],
 cross=[{"seed":211,"count":250,"args":[rotated_r(1,10,1,4,distinct=False),I(1,5)]},
        {"seed":212,"count":150,"args":[rotated_r(1,8,1,2,distinct=False),I(1,3)]}],
 ref="""
    public boolean rotatedContains(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {   // neither half is known to be ordered
                lo++;
                hi--;
            } else if (nums[lo] <= nums[mid]) {
                if (target >= nums[lo] && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (target > nums[mid] && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }""",
 brute="""
    public boolean rotatedContains(int[] nums, int target) {
        for (int x : nums) if (x == target) return true;
        return false;
    }""")

prob(slug="single-in-pairs", stage=2, title="The Value Without a Partner", difficulty="Medium",
 whats="Pairs start on even indexes before the lonely value and on odd ones after it, so the search is for that switch.",
 f=fn("singleInPairs", "int", ("int[]", "sorted")),
 statement="""
Socks come out of the wash sorted by pattern, every pattern in a pair except one lonely sock.

Return the value that appears only once. Every other value appears exactly twice, and `sorted` is in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5 + 1", "sorted.length is odd",
                  "-10^9 <= sorted[i] <= 10^9", "sorted is in non-decreasing order",
                  "exactly one value appears once, every other value appears exactly twice"],
 hints=["Write down the indexes of the first copy of each pair. What do they look like before the lonely value, and after it?",
        "So what can you check at one index to find out which side of it the lonely value is on?",
        "Scanning the whole list works, but what does the sorted order let you do instead?"],
 trigger="“Everything paired except one, sorted” → binary search where the pairing shifts by one index.",
 examples=[([[1,1,2,3,3]],2,"Every value is doubled except 2."),
           ([[5]],5,""),
           ([[1,2,2]],1,"")],
 tests=[[[1]],[[1,1,2]],[[1,2,2]],[[1,1,2,2,3]],[[0,1,1]],[[-3,-3,0,0,7]]],
 gen=[{"seed":2301,"count":2,"args":[pairs_single(100000,1,1000000000)]},
      {"seed":2302,"count":1,"args":[pairs_single(100000,1,300000)]}],
 cross=[{"seed":221,"count":250,"args":[{"kind":"pairsWithSingle","pairs":4,"min":1,"max":30}]},
        {"seed":222,"count":150,"args":[{"kind":"pairsWithSingle","pairs":1,"min":1,"max":9}]},
        {"seed":223,"count":100,"args":[{"kind":"pairsWithSingle","pairs":6,"min":-20,"max":20}]}],
 ref="""
    public int singleInPairs(int[] sorted) {
        int lo = 0, hi = sorted.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (mid % 2 == 1) mid--;                 // look at the start of a would-be pair
            if (sorted[mid] == sorted[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return sorted[lo];
    }""",
 brute="""
    public int singleInPairs(int[] sorted) {
        for (int i = 0; i < sorted.length; i++) {
            boolean left = i > 0 && sorted[i - 1] == sorted[i];
            boolean right = i + 1 < sorted.length && sorted[i + 1] == sorted[i];
            if (!left && !right) return sorted[i];
        }
        return sorted[0];
    }""")

prob(slug="matrix-search-many", stage=2, title="A Matrix That Is One Long List", difficulty="Medium",
 whats="A row-major sorted matrix is a single sorted list in disguise: index i is simply row i / cols, column i % cols.",
 f=fn("countFound", "int", ("int[][]", "matrix"), ("int[]", "targets")),
 statement="""
A storage wall is filled shelf by shelf in increasing order of part number, so reading the shelves top to bottom, each left to right, gives one increasing sequence.

Return how many of the values in `targets` appear somewhere in `matrix`. A value appearing more than once in `targets` is counted each time.
""", constraints=["1 <= rows, cols <= 1000", "1 <= rows * cols <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= matrix[r][c], targets[j] <= 10^9",
                  "reading the rows in order gives a non-decreasing sequence"],
 hints=["Forget the two dimensions for a moment. What would you do with a plain sorted list of all the values?",
        "Given a position i in that imaginary list, which row and column does it correspond to?",
        "Scanning every cell for one target costs rows times cols. What does that become for 100,000 targets?"],
 trigger="“Row-major sorted matrix” → binary search over one flat index and convert with divide and remainder.",
 examples=[([[[1,3,5],[7,9,11]],[9,4,1]],2,"9 and 1 are on the wall, 4 is not."),
           ([[[1]],[1,2]],1,""),
           ([[[2,4]],[3]],0,"")],
 tests=[[[[1]],[1]],[[[1]],[2]],[[[1,2],[3,4]],[1,4]],[[[1,2],[3,4]],[0,5]],[[[5]],[5,5]],[[[1,1],[1,1]],[1]]],
 gen=[{"seed":2401,"count":2,"args":[sorted_matrix(300,300,1,200000),arr(100000,1,200000)]},
      {"seed":2402,"count":1,"args":[sorted_matrix(100,1000,1,1000000000),arr(100000,1,1000000000)]}],
 cross=[{"seed":231,"count":250,"args":[sorted_matrix(3,4,1,20),arrr(1,8,1,20)]},
        {"seed":232,"count":150,"args":[sorted_matrix(2,2,1,6),arrr(1,6,1,6)]}],
 ref="""
    public int countFound(int[][] matrix, int[] targets) {
        int rows = matrix.length, cols = matrix[0].length, found = 0;
        for (int target : targets) {
            int lo = 0, hi = rows * cols - 1;
            while (lo <= hi) {
                int mid = lo + (hi - lo) / 2;
                int value = matrix[mid / cols][mid % cols];
                if (value == target) { found++; break; }
                if (value < target) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return found;
    }""",
 brute="""
    public int countFound(int[][] matrix, int[] targets) {
        int found = 0;
        for (int target : targets) {
            boolean here = false;
            for (int[] row : matrix)
                for (int x : row) if (x == target) { here = true; break; }
            if (here) found++;
        }
        return found;
    }""")

prob(slug="staircase-search", stage=2, title="Searching From the Corner", difficulty="Medium",
 whats="When rows and columns rise separately, the top-right corner is special: one comparison there rules out a whole row or a whole column.",
 f=fn("countFoundGrid", "int", ("int[][]", "grid"), ("int[]", "targets")),
 statement="""
A seating chart is arranged so prices rise to the right along every row and rise downward along every column, but a row does not have to continue where the previous one stopped.

Return how many of the values in `targets` appear somewhere in `grid`. A value appearing more than once in `targets` is counted each time.
""", constraints=["1 <= rows, cols <= 1000", "1 <= rows * cols <= 10^5", "1 <= targets.length <= 10^5",
                  "-10^9 <= grid[r][c], targets[j] <= 10^9",
                  "every row is non-decreasing left to right", "every column is non-decreasing top to bottom"],
 hints=["Reading the rows one after another no longer gives a sorted sequence, so the flat-index trick is out. Which single cell lets you decide something with certainty?",
        "Standing at the top-right corner, what do you learn if that value is too large? And if it is too small?",
        "How many steps can such a walk take before it leaves the grid?"],
 trigger="“Rows and columns each sorted” → start at a corner where the two directions disagree and step once per comparison.",
 examples=[([[[1,4,7],[2,5,8],[3,6,9]],[5,10]],1,"5 is in the grid, 10 is beyond everything."),
           ([[[1]],[1]],1,""),
           ([[[1,2],[2,3]],[2]],1,"")],
 tests=[[[[1]],[2]],[[[1,2],[3,4]],[3]],[[[1,1],[1,1]],[1]],[[[1,5],[2,6]],[5,6,7]],[[[0]],[0]],[[[1,2,3]],[2]]],
 gen=[{"seed":2501,"count":2,"args":[sorted_grid(300,300,1,200000),arr(100000,1,200000)]},
      {"seed":2502,"count":1,"args":[sorted_grid(100,1000,1,1000000000),arr(100000,1,1000000000)]}],
 cross=[{"seed":241,"count":250,"args":[sorted_grid(4,4,1,20),arrr(1,8,1,20)]},
        {"seed":242,"count":150,"args":[sorted_grid(2,3,1,6),arrr(1,6,1,6)]}],
 ref="""
    public int countFoundGrid(int[][] grid, int[] targets) {
        int rows = grid.length, cols = grid[0].length, found = 0;
        for (int target : targets) {
            int r = 0, c = cols - 1;                 // top-right corner
            while (r < rows && c >= 0) {
                if (grid[r][c] == target) { found++; break; }
                if (grid[r][c] > target) c--;        // this whole column is too large
                else r++;                            // this whole row is too small
            }
        }
        return found;
    }""",
 brute="""
    public int countFoundGrid(int[][] grid, int[] targets) {
        int found = 0;
        for (int target : targets) {
            boolean here = false;
            for (int[] row : grid)
                for (int x : row) if (x == target) { here = true; break; }
            if (here) found++;
        }
        return found;
    }""")


# ============================== Stage 4: binary search on the answer ==============================
prob(slug="eating-speed", stage=3, title="How Fast Must She Eat?", difficulty="Medium",
 whats="Binary search the answer itself: guess a speed, check it in one pass, and lean on the fact that any faster speed also works.",
 f=fn("minSpeed", "int", ("int[]", "piles"), ("int", "hours")),
 statement="""
A panda has `piles` of bamboo and `hours` hours before the keeper returns. Each hour she picks one pile and eats up to her chosen speed from it; if the pile is smaller she finishes it and still waits out the hour.

Return the smallest whole speed, in stems per hour, that lets her finish every pile within `hours` hours.
""", constraints=["1 <= piles.length <= 10^5", "1 <= piles[i] <= 10^9",
                  "piles.length <= hours <= 10^9"],
 hints=["Suppose someone tells you a speed. How long would you take to check whether it is fast enough?",
        "If a speed works, what do you know about every larger speed? And if it fails?",
        "So what are you really searching, and between which two bounds?"],
 trigger="“Smallest value that still passes a checkable test” → binary search the answer, with a one-pass feasibility check.",
 examples=[([[3,6,7,11],8],4,"At 4 per hour the piles take 1, 2, 2 and 3 hours, which is exactly 8."),
           ([[5],5],1,"One pile and five hours, so one stem per hour is enough."),
           ([[1,1],2],1,"")],
 tests=[[[1],1],[[1000000000],1],[[1,1,1],3],[[4,4],2],[[2,2],4],[[1000000000],1000000000]],
 gen=[{"seed":2601,"count":2,"args":[arr(100000,1,1000000000),I(100000,120000)]},
      {"seed":2602,"count":1,"args":[arr(100000,1,1000000000),K(100000)]},
      {"seed":2603,"count":1,"args":[arr(100000,500000000,1000000000),I(100000,150000)]}],
 cross=[{"seed":251,"count":250,"args":[arr(5,1,20),I(5,30)]},
        {"seed":252,"count":150,"args":[arr(3,1,9),I(3,12)]}],
 ref="""
    public int minSpeed(int[] piles, int hours) {
        int lo = 1, hi = 1;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (canFinish(piles, mid, hours)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean canFinish(int[] piles, int speed, int hours) {
        long spent = 0;
        for (int p : piles) {
            spent += (p + speed - 1L) / speed;      // round the hours for this pile up
            if (spent > hours) return false;
        }
        return true;
    }""",
 brute="""
    public int minSpeed(int[] piles, int hours) {
        for (int speed = 1; ; speed++) {            // try every speed from the slowest up
            long spent = 0;
            for (int p : piles) spent += (p + speed - 1L) / speed;
            if (spent <= hours) return speed;
        }
    }""")

prob(slug="smallest-divisor", stage=3, title="Smallest Divisor Within a Budget", difficulty="Medium",
 whats="The same guess-and-check shape, which is the lesson: recognising a problem you have already solved.",
 f=fn("smallestDivisor", "int", ("int[]", "nums"), ("int", "threshold")),
 statement="""
A print shop divides every job size by a fixed batch size and rounds each one up to a whole number of batches. The total number of batches must not exceed `threshold`.

Return the smallest whole batch size for which the rounded-up totals add to at most `threshold`.
""", constraints=["1 <= nums.length <= 10^5", "1 <= nums[i] <= 10^9",
                  "nums.length <= threshold <= 10^6"],
 hints=["What happens to the total as the batch size grows?",
        "Which earlier rung had exactly this shape, and what was the trick there?",
        "Between which two values must the answer lie?"],
 trigger="“Smallest divisor keeping a rounded-up sum under a limit” → binary search the divisor.",
 examples=[([[1,2,5,9],6],5,"With 5 the batch counts are 1, 1, 1 and 2, totalling 6; with 4 they would total 7."),
           ([[3],1],3,""),
           ([[1,1],2],1,"")],
 tests=[[[1],1],[[1000000000],1],[[2,2],2],[[2,2],4],[[5,5,5],3],[[1,1,1],3]],
 gen=[{"seed":2701,"count":2,"args":[arr(100000,1,1000000000),I(100000,120000)]},
      {"seed":2702,"count":1,"args":[arr(100000,1,1000000000),K(100000)]},
      {"seed":2703,"count":1,"args":[arr(100000,900000000,1000000000),I(100000,200000)]}],
 cross=[{"seed":261,"count":250,"args":[arr(5,1,20),I(5,30)]},
        {"seed":262,"count":150,"args":[arr(3,1,9),I(3,12)]}],
 ref="""
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (batches(nums, mid) <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long batches(int[] nums, int divisor) {
        long total = 0;
        for (int x : nums) total += (x + divisor - 1L) / divisor;
        return total;
    }""",
 brute="""
    public int smallestDivisor(int[] nums, int threshold) {
        for (int divisor = 1; ; divisor++) {
            long total = 0;
            for (int x : nums) total += (x + divisor - 1L) / divisor;
            if (total <= threshold) return divisor;
        }
    }""")

prob(slug="ship-capacity", stage=3, title="Smallest Lorry That Still Delivers", difficulty="Medium",
 whats="The feasibility check is a greedy simulation rather than a sum, and the search range starts at the largest single item.",
 f=fn("minCapacity", "int", ("int[]", "weights"), ("int", "days")),
 statement="""
Parcels sit on a belt in a fixed order and must be shipped in that order. Each day the lorry is loaded with the next parcels in line, as many as fit, and then leaves.

Return the smallest lorry capacity that gets every parcel away within `days` days.
""", constraints=["1 <= weights.length <= 10^5", "1 <= weights[i] <= 500",
                  "1 <= days <= weights.length"],
 hints=["Given a capacity, how would you work out the number of days it needs?",
        "A capacity below the heaviest parcel can never work. What does that tell you about where to start searching?",
        "And what is the largest capacity you would ever need to consider?"],
 trigger="“Smallest capacity that finishes in time” → binary search the capacity with a greedy day-by-day check.",
 examples=[([[1,2,3,4,5],3],6,"With 6 the loads are 1 + 2 + 3, then 4, then 5."),
           ([[5],1],5,""),
           ([[1,1],2],1,"")],
 tests=[[[1],1],[[500],1],[[1,1,1],3],[[1,1,1],1],[[3,2,1],2],[[500,500],2]],
 gen=[{"seed":2801,"count":2,"args":[arr(100000,1,500),I(1,50)]},
      {"seed":2802,"count":1,"args":[arr(100000,1,500),K(1)]},
      {"seed":2803,"count":1,"args":[arr(100000,500,500),I(1,100)]}],
 cross=[{"seed":271,"count":250,"args":[arr(6,1,20),I(1,6)]},
        {"seed":272,"count":150,"args":[arr(4,1,9),I(1,4)]}],
 ref="""
    public int minCapacity(int[] weights, int days) {
        int lo = 0;
        long total = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);                   // must at least carry the heaviest parcel
            total += w;
        }
        long hi = total;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (daysNeeded(weights, mid) <= days) hi = mid;
            else lo = (int) mid + 1;
        }
        return lo;
    }

    private int daysNeeded(int[] weights, long capacity) {
        int used = 1;
        long load = 0;
        for (int w : weights) {
            if (load + w > capacity) { used++; load = 0; }
            load += w;
        }
        return used;
    }""",
 brute="""
    public int minCapacity(int[] weights, int days) {
        int start = 0;
        for (int w : weights) start = Math.max(start, w);
        for (int capacity = start; ; capacity++) {  // try every capacity upwards
            int used = 1;
            long load = 0;
            for (int w : weights) {
                if (load + w > capacity) { used++; load = 0; }
                load += w;
            }
            if (used <= days) return capacity;
        }
    }""")

prob(slug="bouquet-days", stage=3, title="Waiting for the Bouquets", difficulty="Medium",
 whats="The check counts runs rather than sums, and the impossible case has to be spotted before the search starts.",
 f=fn("minDays", "int", ("int[]", "bloomDay"), ("int", "m"), ("int", "k")),
 statement="""
A row of flowers each open on a known day and stay open afterwards. A bouquet needs `k` flowers that are **next to each other** in the row, and every flower can be used in at most one bouquet.

Return the earliest day on which `m` bouquets can be made, or `-1` if that is never possible.
""", constraints=["1 <= bloomDay.length <= 10^5", "1 <= bloomDay[i] <= 10^9",
                  "1 <= m <= 10^6", "1 <= k <= bloomDay.length"],
 hints=["Given a day, how would you count the bouquets available then?",
        "If a day is good, what about every later day?",
        "Before searching at all, when is the task hopeless no matter how long you wait?"],
 trigger="“Earliest day something becomes possible” → binary search the day, counting adjacent runs to check.",
 examples=[([[1,10,3,10,2],3,1],3,"By day 3 the flowers opening on days 1, 3 and 2 are out, giving three single-flower bouquets."),
           ([[1,10,3,10,2],3,2],-1,"Three bouquets of two flowers would need six flowers, and there are only five."),
           ([[5],1,1],5,"")],
 tests=[[[1],1,1],[[1,2],1,2],[[1,2],2,1],[[7,7,7],1,3],[[1,1,1],2,2],[[1,5,1],2,1]],
 gen=[{"seed":2901,"count":2,"args":[arr(100000,1,1000000000),I(1,1000),I(1,50)]},
      {"seed":2902,"count":1,"args":[arr(100000,1,1000000000),K(1),K(1)]},
      {"seed":2903,"count":1,"args":[arr(100000,1,1000000000),K(1000),K(100)]}],
 cross=[{"seed":281,"count":250,"args":[arr(8,1,20),I(1,4),I(1,4)]},
        {"seed":282,"count":150,"args":[arr(5,1,6),I(1,3),I(1,3)]}],
 ref="""
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = 1, hi = 1;
        for (int d : bloomDay) hi = Math.max(hi, d);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long bouquets(int[] bloomDay, int day, int k) {
        long made = 0;
        int run = 0;
        for (int d : bloomDay) {
            if (d <= day) {
                if (++run == k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    }""",
 brute="""
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int last = 1;
        for (int d : bloomDay) last = Math.max(last, d);
        for (int day = 1; day <= last; day++) {     // wait one day at a time
            long made = 0;
            int run = 0;
            for (int d : bloomDay) {
                if (d <= day) {
                    if (++run == k) { made++; run = 0; }
                } else run = 0;
            }
            if (made >= m) return day;
        }
        return -1;
    }""")

prob(slug="split-largest-sum", stage=3, title="Split to Shrink the Biggest Part", difficulty="Hard",
 whats="“Make the largest part as small as possible” is the same search again, with a greedy check counting how many parts a guess needs.",
 f=fn("splitMinLargest", "int", ("int[]", "nums"), ("int", "k")),
 statement="""
A reading list must be shared between `k` people. Each person takes a block of consecutive items, every item goes to exactly one person, and nobody gets an empty block.

Return the smallest possible value for the largest block total.
""", constraints=["1 <= nums.length <= 1000", "0 <= nums[i] <= 10^6",
                  "1 <= k <= nums.length"],
 hints=["Imagine someone proposes a limit on how big any block may be. How would you check it is achievable with k blocks?",
        "Filling each block as full as possible before starting the next one: why is that the best way to use a given limit?",
        "Which earlier rung in this stage had the very same feasibility check?"],
 trigger="“Minimise the largest part” → binary search that largest value and count the parts greedily.",
 examples=[([[7,2,5,10,8],2],18,"The split 7, 2, 5 and 10, 8 gives totals 14 and 18, and nothing does better."),
           ([[1,2,3],3],3,"Every person gets a single item."),
           ([[5],1],5,"")],
 tests=[[[1],1],[[0,0],1],[[1,1,1],2],[[1000000],1],[[1,2,3,4],2],[[2,2,2],3]],
 gen=[{"seed":3001,"count":2,"args":[arr(1000,0,1000000),I(1,10)]},
      {"seed":3002,"count":1,"args":[arr(1000,1000000,1000000),K(1)]},
      {"seed":3003,"count":1,"args":[arr(1000,0,1000000),K(2)]}],
 cross=[{"seed":291,"count":250,"args":[arr(8,0,20),I(1,8)]},
        {"seed":292,"count":150,"args":[arr(5,0,9),I(1,5)]}],
 ref="""
    public int splitMinLargest(int[] nums, int k) {
        int lo = 0;
        long total = 0;
        for (int x : nums) {
            lo = Math.max(lo, x);
            total += x;
        }
        long hi = total;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (partsNeeded(nums, mid) <= k) hi = mid;
            else lo = (int) mid + 1;
        }
        return lo;
    }

    private int partsNeeded(int[] nums, long limit) {
        int parts = 1;
        long load = 0;
        for (int x : nums) {
            if (load + x > limit) { parts++; load = 0; }
            load += x;
        }
        return parts;
    }""",
 brute="""
    public int splitMinLargest(int[] nums, int k) {
        int start = 0;
        for (int x : nums) start = Math.max(start, x);
        for (int limit = start; ; limit++) {        // raise the allowance one at a time
            int parts = 1;
            long load = 0;
            for (int x : nums) {
                if (load + x > limit) { parts++; load = 0; }
                load += x;
            }
            if (parts <= k) return limit;
        }
    }""")

prob(slug="magnetic-spread", stage=3, title="Spreading Them Out", difficulty="Medium",
 whats="Max-min instead of min-max: guess the gap, place greedily from the left, and keep the largest gap that still fits everything in.",
 f=fn("maxMinGap", "int", ("int[]", "positions"), ("int", "balls")),
 statement="""
A workshop has sockets at given positions along a bench and must plug in `balls` magnets. Magnets repel, so the arrangement should make the **closest pair** as far apart as possible.

Return the largest possible distance between the two closest magnets. All socket positions are different.
""", constraints=["2 <= positions.length <= 10^5", "1 <= positions[i] <= 10^9",
                  "2 <= balls <= positions.length", "the positions are all different"],
 hints=["Suppose someone proposes a minimum spacing. How would you check that many magnets fit with at least that gap?",
        "Placing a magnet as early as possible: why does that never cost you a later one?",
        "A larger spacing is harder to satisfy, not easier. Which way does that make the search run?"],
 trigger="“Make the smallest gap as large as possible” → binary search the gap, placing greedily to check.",
 examples=[([[1,2,8,4,9],3],3,"Magnets at 1, 4 and 8 leave gaps of 3 and 4, so the closest pair is 3 apart."),
           ([[1,2],2],1,""),
           ([[1,10],2],9,"")],
 tests=[[[1,2],2],[[1,1000000000],2],[[1,2,3],2],[[1,2,3],3],[[5,1,3],2],[[1,2,3,4],2]],
 gen=[{"seed":3101,"count":2,"args":[arr(100000,1,1000000000,distinct=True),I(2,1000)]},
      {"seed":3102,"count":1,"args":[arr(100000,1,1000000000,distinct=True),K(2)]},
      {"seed":3103,"count":1,"args":[arr(100000,1,200000,distinct=True),I(2,50000)]}],
 cross=[{"seed":301,"count":250,"args":[arr(6,1,30,distinct=True),I(2,6)]},
        {"seed":302,"count":150,"args":[arr(4,1,15,distinct=True),I(2,4)]}],
 ref="""
    public int maxMinGap(int[] positions, int balls) {
        int[] at = positions.clone();
        Arrays.sort(at);
        int lo = 0, hi = at[at.length - 1] - at[0];
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;       // round up, we want the largest that works
            if (fits(at, mid, balls)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean fits(int[] at, int gap, int balls) {
        int placed = 1;
        long last = at[0];
        for (int i = 1; i < at.length; i++)
            if (at[i] - last >= gap) {
                placed++;
                last = at[i];
            }
        return placed >= balls;
    }""",
 brute="""
    public int maxMinGap(int[] positions, int balls) {
        int[] at = positions.clone();
        Arrays.sort(at);
        int best = 0;
        for (int gap = 0; gap <= at[at.length - 1] - at[0]; gap++) {   // try every gap
            int placed = 1;
            long last = at[0];
            for (int i = 1; i < at.length; i++)
                if (at[i] - last >= gap) {
                    placed++;
                    last = at[i];
                }
            if (placed >= balls) best = gap;
        }
        return best;
    }""")

prob(slug="battery-runtime", stage=3, title="How Long Can They All Run?", difficulty="Hard",
 whats="The feasibility test is one inequality over the whole input, and the answers are large enough that the search itself has to run in long.",
 f=fn("maxRunTime", "long", ("int", "n"), ("int[]", "batteries")),
 statement="""
A workshop runs `n` devices at once, each needing exactly one battery at any moment. Batteries can be swapped between devices as often as you like, instantly, and each battery holds the stated number of minutes of charge.

Return the largest whole number of minutes for which all `n` devices can run at the same time.
""", constraints=["1 <= n <= batteries.length <= 10^5", "1 <= batteries[i] <= 10^9"],
 hints=["Suppose you aim for exactly T minutes. How much charge does one device need, and how much can a single battery usefully contribute?",
        "A battery holding more than T minutes cannot give more than T minutes to the run. What does the total usable charge come to?",
        "The answer can reach a hundred trillion. Does your search variable still fit in an int?"],
 trigger="“Longest time everything can run together” → binary search the time, checking a capped-sum inequality.",
 examples=[([2,[3,3,3]],4,"Two devices for 4 minutes need 8 battery-minutes, and the three batteries supply 3 + 3 + 2."),
           ([1,[5]],5,""),
           ([2,[1,1]],1,"")],
 tests=[[1,[1]],[2,[1,1]],[3,[1,1,1]],[1,[1000000000]],[2,[1,1000000000]],[2,[10,10,10,10]]],
 gen=[{"seed":3201,"count":2,"args":[K(50000),arr(100000,1,1000000000)]},
      {"seed":3202,"count":1,"args":[K(1),arr(100000,1,1000000000)]},
      {"seed":3203,"count":1,"args":[K(99999),arr(100000,1,1000000000)]}],
 cross=[{"seed":311,"count":250,"args":[I(1,4),arr(6,1,100)]},
        {"seed":312,"count":150,"args":[I(1,3),arr(4,1,20)]}],
 ref="""
    public long maxRunTime(int n, int[] batteries) {
        long total = 0;
        for (int b : batteries) total += b;
        long lo = 0, hi = total / n;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;      // round up, we want the largest that works
            if (enough(batteries, n, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean enough(int[] batteries, int n, long minutes) {
        long usable = 0;
        for (int b : batteries) {
            usable += Math.min(b, minutes);         // charge beyond `minutes` cannot be used by one device
            if (usable >= n * minutes) return true;
        }
        return usable >= n * minutes;
    }""",
 brute="""
    public long maxRunTime(int n, int[] batteries) {
        long total = 0;
        for (int b : batteries) total += b;
        for (long minutes = 0; ; minutes++) {       // step the target up one minute at a time
            long usable = 0;
            for (int b : batteries) usable += Math.min(b, minutes + 1);
            if (usable < n * (minutes + 1)) return minutes;
        }
    }""")

# ============================== Stage 5: harder searches ==============================
prob(slug="kth-in-sorted-grid", stage=4, title="k-th Smallest in a Sorted Grid", difficulty="Medium",
 whats="Search over VALUES rather than positions: for a guessed value, count how many entries do not exceed it.",
 f=fn("kthSmallestGrid", "int", ("int[][]", "grid"), ("int", "k")),
 statement="""
A price grid rises to the right along every row and downward along every column, but the rows do not continue where each other stopped. A buyer wants the `k`-th cheapest price overall, counting repeats separately.

Return the `k`-th smallest value in `grid`.
""", constraints=["1 <= rows, cols <= 300", "-10^9 <= grid[r][c] <= 10^9",
                  "1 <= k <= rows * cols",
                  "every row is non-decreasing left to right", "every column is non-decreasing top to bottom"],
 hints=["You cannot index the sorted order directly here. But for a given value, can you count how many entries are at most that value?",
        "Which earlier rung walked such a grid in one pass?",
        "If exactly that many entries are at or below your guess, is your guess necessarily one of the grid's values?"],
 trigger="“k-th smallest when you cannot sort” → binary search the value and count entries at or below it.",
 examples=[([[[1,3],[2,4]],3],3,"In order the values are 1, 2, 3, 4."),
           ([[[1,2],[1,3]],2],1,"In order the values are 1, 1, 2, 3, so the second is 1."),
           ([[[1]],1],1,"")],
 tests=[[[[1,2]],2],[[[1],[2]],1],[[[5,5],[5,5]],3],[[[-1,0],[0,1]],2],[[[1,2],[3,4]],4],[[[1,2],[3,4]],1]],
 gen=[{"seed":3301,"count":2,"args":[sorted_grid(300,300,-1000000000,1000000000),I(1,90000)]},
      {"seed":3302,"count":1,"args":[sorted_grid(300,300,1,5),I(1,90000)]},
      {"seed":3303,"count":1,"args":[sorted_grid(300,300,-1000,1000),K(45000)]}],
 cross=[{"seed":321,"count":250,"args":[sorted_grid(4,4,1,20),I(1,16)]},
        {"seed":322,"count":150,"args":[sorted_grid(3,2,1,5),I(1,6)]}],
 ref="""
    public int kthSmallestGrid(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        int lo = grid[0][0], hi = grid[rows - 1][cols - 1];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countAtMost(grid, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    /** Entries <= value, found by walking the staircase from the bottom-left corner. */
    private int countAtMost(int[][] grid, int value) {
        int rows = grid.length, cols = grid[0].length;
        int count = 0, c = 0;
        for (int r = rows - 1; r >= 0; r--) {
            while (c < cols && grid[r][c] <= value) c++;
            count += c;
        }
        return count;
    }""",
 brute="""
    public int kthSmallestGrid(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        int[] all = new int[rows * cols];
        int at = 0;
        for (int[] row : grid) for (int x : row) all[at++] = x;
        Arrays.sort(all);
        return all[k - 1];
    }""")

prob(slug="kth-pair-distance", stage=4, title="k-th Smallest Gap", difficulty="Hard",
 whats="Search the distance and count the pairs within it using a sliding window, so no pair is ever listed.",
 f=fn("kthPairDistance", "int", ("int[]", "nums"), ("int", "k")),
 statement="""
A surveyor has marker readings along a road and wants the `k`-th smallest separation between any two markers, where every unordered pair of positions counts once, including pairs that happen to share a reading.

Write down the distance for each of the pairs and sort those distances; return the `k`-th value.
""", constraints=["2 <= nums.length <= 10^5", "0 <= nums[i] <= 10^6",
                  "1 <= k <= nums.length * (nums.length - 1) / 2"],
 hints=["Listing every pair is out of the question for large inputs. For a guessed distance, can you count the pairs no further apart than that?",
        "After sorting the readings, for each right-hand reading how far left can its partner be?",
        "The smallest distance with at least k pairs within it: why is that the answer?"],
 trigger="“k-th smallest pair distance” → binary search the distance and count pairs with a sliding window.",
 examples=[([[1,3,1],1],0,"The two 1s are no distance apart, which is the smallest gap."),
           ([[1,3,1],2],2,"The three gaps are 0, 2 and 2."),
           ([[1,6],1],5,"")],
 tests=[[[1,1],1],[[1,5],1],[[1,2,3],2],[[1,2,3],3],[[0,1000000],1],[[5,5,5],3]],
 gen=[{"seed":3401,"count":2,"args":[arr(100000,0,1000000),I(1,100000)]},
      {"seed":3402,"count":1,"args":[arr(100000,0,10),K(1)]},
      {"seed":3403,"count":1,"args":[arr(100000,0,1000000),K(1)]}],
 cross=[{"seed":331,"count":150,"args":[arr(6,0,20),I(1,15)]},
        {"seed":332,"count":150,"args":[arr(4,0,10),I(1,6)]},
        {"seed":333,"count":100,"args":[arr(8,0,30),I(1,28)]}],
 ref="""
    public int kthPairDistance(int[] nums, int k) {
        int[] at = nums.clone();
        Arrays.sort(at);
        int lo = 0, hi = at[at.length - 1] - at[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pairsWithin(at, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long pairsWithin(int[] at, int distance) {
        long pairs = 0;
        int left = 0;
        for (int right = 0; right < at.length; right++) {
            while (at[right] - at[left] > distance) left++;
            pairs += right - left;                  // every partner inside the window
        }
        return pairs;
    }""",
 brute="""
    public int kthPairDistance(int[] nums, int k) {
        for (int distance = 0; ; distance++) {      // smallest distance with at least k pairs inside it
            long pairs = 0;
            for (int i = 0; i < nums.length; i++)
                for (int j = i + 1; j < nums.length; j++)
                    if (Math.abs(nums[i] - nums[j]) <= distance) pairs++;
            if (pairs >= k) return distance;
        }
    }""")

prob(slug="median-two-sorted", stage=4, title="Median of Two Sorted Lists", difficulty="Hard",
 whats="Search for the cut in the shorter list that puts exactly half the values on the left of both cuts together.",
 f=fn("medianTwoSorted", "double", ("int[]", "a"), ("int[]", "b")),
 compare="FLOAT",
 statement="""
Two clinics each hand over a sorted list of waiting times, and the health board wants the median of the two lists combined.

Return the median of all the values of `a` and `b` together. When the combined count is even, the median is the average of the two middle values. At least one of the two lists is non-empty.
""", constraints=["0 <= a.length, b.length <= 10^5", "1 <= a.length + b.length",
                  "-10^9 <= a[i], b[i] <= 10^9", "a and b are each in non-decreasing order",
                  "an answer within 10^-5 of the true value is accepted"],
 hints=["The median splits the combined values into a left half and a right half of known sizes. If you choose how many come from a, is the number from b forced?",
        "What has to be true at the boundary for such a split to be the right one?",
        "Searching only the shorter list keeps the range small. Why is that enough?"],
 trigger="“Median or k-th of two sorted lists in log time” → binary search the cut in the shorter one.",
 examples=[([[1,3],[2]],2.0,"Together they read 1, 2, 3."),
           ([[1,2],[3,4]],2.5,"Together they read 1, 2, 3, 4, and the middle two average to 2.5."),
           ([[],[5]],5.0,"")],
 tests=[[[1],[1]],[[1],[]],[[],[2,4]],[[1,2,3],[4,5,6]],[[-1000000000],[1000000000]],[[1,1],[1,1]]],
 gen=[{"seed":3501,"count":2,"args":[arr(100000,-1000000000,1000000000,sorted=True),arr(100000,-1000000000,1000000000,sorted=True)]},
      {"seed":3502,"count":1,"args":[arr(1,-1000,1000,sorted=True),arr(100000,-1000,1000,sorted=True)]},
      {"seed":3503,"count":1,"args":[arr(100000,1,5,sorted=True),arr(100000,1,5,sorted=True)]}],
 cross=[{"seed":341,"count":250,"args":[arrr(0,8,-9,9,sorted=True),arrr(1,8,-9,9,sorted=True)]},
        {"seed":342,"count":150,"args":[arrr(1,5,-3,3,sorted=True),arrr(0,5,-3,3,sorted=True)]}],
 ref="""
    public double medianTwoSorted(int[] a, int[] b) {
        if (a.length > b.length) return medianTwoSorted(b, a);
        int n = a.length, m = b.length, half = (n + m + 1) / 2;
        int lo = 0, hi = n;
        while (lo < hi) {                           // smallest cut in a that is large enough
            int cut = lo + (hi - lo) / 2;
            if (a[cut] < b[half - cut - 1]) lo = cut + 1;
            else hi = cut;
        }
        int cutA = lo, cutB = half - cutA;
        long leftMax = Long.MIN_VALUE;
        if (cutA > 0) leftMax = Math.max(leftMax, a[cutA - 1]);
        if (cutB > 0) leftMax = Math.max(leftMax, b[cutB - 1]);
        if ((n + m) % 2 == 1) return leftMax;
        long rightMin = Long.MAX_VALUE;
        if (cutA < n) rightMin = Math.min(rightMin, a[cutA]);
        if (cutB < m) rightMin = Math.min(rightMin, b[cutB]);
        return (leftMax + rightMin) / 2.0;
    }""",
 brute="""
    public double medianTwoSorted(int[] a, int[] b) {
        int[] all = new int[a.length + b.length];
        int at = 0;
        for (int x : a) all[at++] = x;
        for (int x : b) all[at++] = x;
        Arrays.sort(all);
        int n = all.length;
        return n % 2 == 1 ? all[n / 2] : ((long) all[n / 2 - 1] + all[n / 2]) / 2.0;
    }""")


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "binary-search", "stage": p["stage"], "order": i, "title": p["title"],
                "difficulty": p["difficulty"], "whatsNew": p["whats"], "function": p["f"],
                "timeLimitMs": p.get("tl", 1000), "hints": p["hints"], "trigger": p["trigger"]}
        if p.get("compare"): meta["compare"] = p["compare"]
        with open(os.path.join(d, "problem.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
        st = textwrap.dedent(p["statement"]).strip() + "\n\n**Constraints**\n" + "\n".join(f"- `{c}`" for c in p["constraints"]) + "\n"
        with open(os.path.join(d, "statement.md"), "w", encoding="utf-8") as f:
            f.write(st)
        for name, body in (("Solution.java", p["ref"]), ("Brute.java", p["brute"])):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write("import java.util.*;\n\nclass Solution {" + body + "\n}\n")
        tests = {"examples": [{"input": a, "output": o, **({"explanation": e} if e else {})} for a, o, e in p["examples"]],
                 "tests": [{"input": t} for t in p["tests"]],
                 "generated": p["gen"], "crosscheck": p["cross"]}
        with open(os.path.join(d, "tests.json"), "w", encoding="utf-8") as f:
            json.dump(tests, f, ensure_ascii=False, separators=(",", ":"))
    print(len(P), "problems written")

if __name__ == "__main__":
    main()
