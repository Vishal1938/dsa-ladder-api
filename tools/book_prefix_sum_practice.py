"""Practice expansion for the Prefix Sums problem book: +24 rungs, then the whole book is renumbered.

Run:  python3 tools/book_prefix_sum_practice.py

The 23 problems the book already had are NOT regenerated — user progress is keyed by slug, so their slug,
statement, solutions and tests must stay exactly as they are. For those this script changes two things only:
the `"order"` line of problem.json (a targeted line rewrite, not a JSON round-trip, so nothing else in the file
can shift) and the NN- prefix of the directory. Everything else about them is left byte-for-byte alone.

New rungs are inserted at the positions below and come in four kinds: TWIN (same idea, new disguise), BRIDGE (a
smaller step before a harder rung), NEW (a pattern the book did not have) and REVIEW (stage 5, which says nothing
about which idea applies). Every new whatsNew names the earlier rung it repeats or extends — that link is the point.
"""
import json, os, re, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "prefix-sum")

# ---------------------------------------------------------------- the whole book, in final order
BOOK = [
    (0, ["running-total", "range-sum-queries", "range-average-queries", "balance-point",
         "safe-starting-balance", "good-split-points", "min-split-difference", "best-k-window",
         "points-from-both-ends"]),
    (1, ["zero-sum-exists", "count-zero-sum", "longest-zero-sum", "count-sum-k", "count-sum-k-binary",
         "count-k-odd-subarrays", "longest-sum-k", "even-sum-subarrays", "count-odd-sum-subarrays",
         "divisible-subarrays", "balanced-moves", "equal-zeros-ones-count", "longest-balanced-letters",
         "more-good-days"]),
    (2, ["row-range-queries", "grid-region-sums", "count-marked-in-rect", "neighbourhood-sums",
         "best-k-square", "largest-square-budget"]),
    (3, ["range-add-updates", "coverage-at-least-k", "peak-visitors", "min-meeting-rooms",
         "brightest-position", "shuttle-capacity", "rect-add-updates"]),
    (4, ["range-xor-queries", "vowel-count-queries", "distinct-letters-queries", "range-product-sign",
         "palindrome-rearrange-queries", "even-vowels-longest", "count-all-even"]),
    (5, ["balanced-ab-count", "min-flips-sorted", "updates-then-queries", "circular-range-sums"]),
]

NEW = {}

def prob(**k):
    NEW[k["slug"]] = k

def fn(name, returns, *params):
    return {"name": name, "returns": returns, "params": [{"name": n, "type": t} for t, n in params]}

def arr(n, lo, hi, **opt):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi, **opt}

def arrr(nmin, nmax, lo, hi, **opt):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi, **opt}

def bits(n):
    return {"kind": "bits", "n": n}

def bitsr(nmin, nmax):
    return {"kind": "bits", "nMin": nmin, "nMax": nmax}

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

def chars(rows, cols, alpha="#."):
    return {"kind": "wordArray", "n": rows, "minLen": cols, "maxLen": cols, "alphabet": alpha}

def ranges(q, of=0, wide=False):
    return {"kind": "ranges", "q": q, "of": of, **({"wide": True} if wide else {})}

def rects(q, of=0, wide=False):
    return {"kind": "rects", "q": q, "of": of, **({"wide": True} if wide else {})}

def row_ranges(q, of=0, wide=False):
    return {"kind": "rowRanges", "q": q, "of": of, **({"wide": True} if wide else {})}

def rect_updates(q, rows, cols, lo, hi, wide=False):
    return {"kind": "rectUpdates", "q": q, "rows": rows, "cols": cols, "min": lo, "max": hi,
            **({"wide": True} if wide else {})}

def updates(q, of, lo, hi, wide=False):
    return {"kind": "updates", "q": q, "of": of, "min": lo, "max": hi, **({"wide": True} if wide else {})}

def intervals(q, max_time, max_len=None):
    return {"kind": "intervals", "q": q, "maxTime": max_time, **({"maxLen": max_len} if max_len else {})}

# ============================== Stage 0: prefix arrays ==============================
prob(slug="range-average-queries", stage=0, title="Range Average Queries", difficulty="Easy", compare="FLOAT",
 whats="Same as Range Sum Queries, but each answer is a mean: the range sum divided by how many numbers the range holds.",
 f=fn("rangeAverages", "double[]", ("int[]", "nums"), ("int[][]", "queries")),
 statement="""
A weather station stores one temperature reading per hour in `nums`. Each question `queries[j] = [l, r]` asks for the **average** reading over hours `l` to `r`, both ends included.

Return an array `answer` where `answer[j]` is that average.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= queries.length <= 2 * 10^5",
                  "-10^4 <= nums[i] <= 10^4", "0 <= l <= r < nums.length",
                  "an answer within 10^-5 of the correct average is accepted"],
 hints=["Which earlier rung already answers the sum of a range in constant time?",
        "Once you have the sum of nums[l..r], what else do you need to turn it into an average?",
        "How many numbers does the range l..r contain?"],
 trigger="“Average over a range, many times” → prefix sums, then divide by the length.",
 examples=[([[4, 8, 6], [[0, 2], [1, 1]]], [6.0, 8.0], "18 over three hours, then 8 over one."),
           ([[-2, 2], [[0, 1]]], [0.0], ""),
           ([[1, 2], [[0, 0], [1, 1]]], [1.0, 2.0], "")],
 tests=[[[5], [[0, 0]]], [[3, 3, 3], [[0, 2]]], [[-10000, 10000], [[0, 1]]],
        [[1, 2, 3, 4], [[1, 2], [0, 3], [3, 3]]], [[0, 0, 0], [[0, 1], [1, 2]]]],
 gen=[{"seed": 2101, "count": 1, "args": [arr(200000, -10000, 10000), ranges(200000, 0, True)]},
      {"seed": 2102, "count": 1, "args": [arr(200000, -10000, 10000), ranges(200000, 0)]},
      {"seed": 2103, "count": 1, "args": [arr(200000, 7, 7), ranges(200000, 0, True)]}],
 cross=[{"seed": 211, "count": 150, "args": [arrr(1, 12, -20, 20), ranges(6, 0)]},
        {"seed": 212, "count": 100, "args": [arrr(1, 5, -3, 3), ranges(4, 0)]}],
 ref="""
    public double[] rangeAverages(int[] nums, int[][] queries) {
        long[] prefix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        double[] answer = new double[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            answer[j] = (double) (prefix[r + 1] - prefix[l]) / (r - l + 1);
        }
        return answer;
    }""",
 brute="""
    public double[] rangeAverages(int[] nums, int[][] queries) {
        double[] answer = new double[queries.length];
        for (int j = 0; j < queries.length; j++) {
            long sum = 0;                                    // add the range up again for every question
            for (int i = queries[j][0]; i <= queries[j][1]; i++) sum += nums[i];
            answer[j] = (double) sum / (queries[j][1] - queries[j][0] + 1);
        }
        return answer;
    }""")

prob(slug="min-split-difference", stage=0, title="Fairest Split", difficulty="Easy",
 whats="Same split walk as Good Split Points, but instead of counting the good splits you keep the smallest gap between the two sides.",
 f=fn("minSplitDiff", "long", ("int[]", "nums")),
 statement="""
A conveyor belt carries parcels, and the line has to be cut in one place so that two teams each take a non-empty run of it: the parcels before the cut and the parcels after it.

Return the smallest possible difference between the two teams' total weights, as an absolute value.
""", constraints=["2 <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4"],
 hints=["If you know the total of everything and the total to the left of the cut, do you need a second pass for the right side?",
        "What does the difference between the two sides look like in terms of the left total and the whole total?",
        "Which cuts are allowed, given that both sides have to hold at least one parcel?"],
 trigger="“Cut the line into two parts and compare them” → one running prefix against the total.",
 examples=[([[1, 2, 3]], 0, "Cutting after the 2 leaves 3 on each side."),
           ([[10, -2]], 12, "The only cut gives 10 against −2."),
           ([[5, 5, 5, 5]], 0, "")],
 tests=[[[1, 1]], [[-1, -1, -1]], [[10000, -10000]], [[1, 2, 3, 4, 5]], [[0, 0]], [[7, 1, 1, 1, 1, 1, 1, 1]]],
 gen=[{"seed": 2201, "count": 1, "args": [arr(200000, -10000, 10000)]},
      {"seed": 2202, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 2203, "count": 1, "args": [arr(200000, -10000, -10000)]},
      {"seed": 2204, "count": 1, "args": [arr(199999, -10000, 10000)]}],
 cross=[{"seed": 221, "count": 150, "args": [arrr(2, 12, -20, 20)]},
        {"seed": 222, "count": 100, "args": [arrr(2, 5, -3, 3)]}],
 ref="""
    public long minSplitDiff(int[] nums) {
        long total = 0;
        for (int value : nums) total += value;
        long left = 0, best = Long.MAX_VALUE;
        for (int i = 0; i + 1 < nums.length; i++) {          // the cut after i, so both sides stay non-empty
            left += nums[i];
            best = Math.min(best, Math.abs(2 * left - total));
        }
        return best;
    }""",
 brute="""
    public long minSplitDiff(int[] nums) {
        long[] prefix = new long[nums.length + 1];           // both sides read off two full arrays instead
        long[] suffix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        for (int i = nums.length - 1; i >= 0; i--) suffix[i] = suffix[i + 1] + nums[i];
        long best = Long.MAX_VALUE;
        for (int cut = 1; cut < nums.length; cut++) best = Math.min(best, Math.abs(prefix[cut] - suffix[cut]));
        return best;
    }""")

prob(slug="points-from-both-ends", stage=0, title="Cards From Both Ends", difficulty="Medium",
 whats="New shape: the run you keep is at the two ENDS, not in the middle — i cards off the left and k − i off the right, each total a prefix or a suffix sum.",
 f=fn("maxEndsScore", "long", ("int[]", "cards"), ("int", "k")),
 statement="""
A row of cards is laid out face up, each worth some number of points, which may be negative. A player must take exactly `k` cards, and every card taken has to come from one end of the row or the other.

Return the largest total the player can finish with.
""", constraints=["1 <= k <= cards.length <= 2 * 10^5", "-10^4 <= cards[i] <= 10^4"],
 hints=["Whatever the player does, how many cards come off the left and how many off the right?",
        "How many different left/right splits are there, and how quickly can you score one of them?",
        "What is the total of the first i cards, and of the last k − i?"],
 trigger="“Take k items from either end” → try every split, with a prefix sum and a suffix sum.",
 examples=[([[3, 1, 9, 2], 2], 11, "Two cards off the right end, the 9 and the 2."),
           ([[5], 1], 5, ""),
           ([[-1, -2, -3], 3], -6, "Every card has to be taken, so there is no choice.")],
 tests=[[[1], 1], [[1, 2], 1], [[1, 2], 2], [[-5, 10, -5], 1], [[4, 4, 4, 4], 2], [[10000, -10000, 10000], 2]],
 gen=[{"seed": 2301, "count": 1, "args": [arr(200000, -10000, 10000), I(1, 200000)]},
      {"seed": 2302, "count": 1, "args": [arr(200000, -10000, 10000), K(1)]},
      {"seed": 2303, "count": 1, "args": [arr(200000, -10000, 10000), K(200000)]},
      {"seed": 2304, "count": 1, "args": [arr(200000, 1, 10000), I(1, 200000)]}],
 # fixed lengths, so every k drawn really satisfies k <= cards.length
 cross=[{"seed": 231, "count": 120, "args": [arr(10, -20, 20), I(1, 10)]},
        {"seed": 232, "count": 80, "args": [arr(4, -5, 5), I(1, 4)]},
        {"seed": 233, "count": 50, "args": [arr(1, -5, 5), K(1)]}],
 ref="""
    public long maxEndsScore(int[] cards, int k) {
        long fromLeft = 0;
        for (int i = 0; i < k; i++) fromLeft += cards[i];    // start with every card off the left
        long best = fromLeft, taken = fromLeft;
        for (int i = 1; i <= k; i++) {                       // then swap them for cards off the right, one by one
            taken -= cards[k - i];
            taken += cards[cards.length - i];
            best = Math.max(best, taken);
        }
        return best;
    }""",
 brute="""
    public long maxEndsScore(int[] cards, int k) {
        // the cards left behind are one run of length n - k, so take the total minus the worst such run
        int n = cards.length, keep = n - k;
        long total = 0;
        for (int value : cards) total += value;
        if (keep == 0) return total;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + cards[i];
        long smallestRun = Long.MAX_VALUE;
        for (int start = 0; start + keep <= n; start++)
            smallestRun = Math.min(smallestRun, prefix[start + keep] - prefix[start]);
        return total - smallestRun;
    }""")

# ============================== Stage 1: prefix + hashmap ==============================
prob(slug="longest-zero-sum", stage=1, title="Longest Stretch That Cancels Out", difficulty="Medium",
 whats="Same prefix map as Count Zero Sum, but remember where each prefix appeared FIRST instead of how often — the step before Longest Sum K.",
 f=fn("longestZeroSum", "int", ("int[]", "nums")),
 statement="""
A rowing crew logs the metres gained or lost on each stroke. A stretch of strokes is **wasted** if the boat ends it exactly where that stretch started.

Return the length of the longest wasted stretch, or `0` if there is none.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4"],
 hints=["Two positions where the running total is the same say something about the strokes in between. What?",
        "For the longest such stretch, which of the two positions matters — the earliest or the latest?",
        "What running total has been reached before any stroke at all, and where does that sit?"],
 trigger="“Longest stretch summing to zero” → remember the first position of each running total.",
 examples=[([[1, -1, 3]], 2, "The first two strokes cancel out."),
           ([[2, 3]], 0, "The boat never returns to an earlier point."),
           ([[0, 0, 0]], 3, "")],
 tests=[[[0]], [[1]], [[1, -1]], [[3, -3, 3, -3]], [[-2, 2, -2]], [[5, 1, -1, -5, 2]]],
 gen=[{"seed": 2401, "count": 1, "args": [arr(200000, -10000, 10000)]},
      {"seed": 2402, "count": 1, "args": [arr(200000, -2, 2)]},
      {"seed": 2403, "count": 1, "args": [arr(200000, 0, 0)]},
      {"seed": 2404, "count": 1, "args": [arr(200000, 1, 10000)]}],
 cross=[{"seed": 241, "count": 150, "args": [arrr(1, 12, -4, 4)]},
        {"seed": 242, "count": 100, "args": [arrr(1, 6, -2, 2)]}],
 ref="""
    public int longestZeroSum(int[] nums) {
        Map<Long, Integer> firstAt = new HashMap<>();
        firstAt.put(0L, -1);                                 // the empty prefix sits before position 0
        long sum = 0;
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            Integer seen = firstAt.get(sum);
            if (seen == null) firstAt.put(sum, i);
            else best = Math.max(best, i - seen);
        }
        return best;
    }""",
 brute="""
    public int longestZeroSum(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {              // add up every stretch from scratch
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum == 0) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

prob(slug="count-sum-k-binary", stage=1, title="Switches Adding to a Goal", difficulty="Medium",
 whats="Same map of prefix counts as Count Sum K, with the values cut down to 0 and 1 — watch what happens when the goal is 0.",
 f=fn("countBinarySum", "long", ("int[]", "bits"), ("int", "goal")),
 statement="""
A test rig records each switch as `1` (on) or `0` (off). An engineer wants to know how many contiguous runs of switches have exactly `goal` of them on.

Return that count.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits[i] is 0 or 1", "0 <= goal <= bits.length"],
 hints=["Which earlier rung counted the runs adding to a given total, and does anything about it change here?",
        "The running total only ever goes up by 0 or 1. Does that make the method simpler or just faster?",
        "What does a goal of 0 ask for, and does your method still answer it?"],
 trigger="“How many runs add up to the goal?” → a map counting how often each running total has been seen.",
 examples=[([[1, 0, 1], 1], 4, "The single 1s, and the runs 1,0 and 0,1."),
           ([[0, 0], 0], 3, "Both single switches and the pair are all off."),
           ([[1, 1], 2], 1, "")],
 tests=[[[0], 0], [[0], 1], [[1], 1], [[1, 1, 1], 0], [[1, 0, 1, 0, 1], 2], [[0, 0, 0], 2]],
 gen=[{"seed": 2501, "count": 1, "args": [bits(200000), I(0, 200000)]},
      {"seed": 2502, "count": 1, "args": [bits(200000), K(0)]},
      {"seed": 2503, "count": 1, "args": [bits(200000), I(0, 100)]},
      {"seed": 2504, "count": 1, "args": [bits(200000), K(100000)]}],
 # fixed lengths, so every goal drawn really satisfies goal <= bits.length
 cross=[{"seed": 251, "count": 120, "args": [bits(12), I(0, 12)]},
        {"seed": 252, "count": 80, "args": [bits(6), I(0, 6)]},
        {"seed": 253, "count": 50, "args": [bits(1), I(0, 1)]}],
 ref="""
    public long countBinarySum(int[] bits, int goal) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);                                     // the empty prefix has no switches on
        long count = 0;
        int sum = 0;
        for (int value : bits) {
            sum += value;
            count += seen.getOrDefault(sum - goal, 0L);
            seen.merge(sum, 1L, Long::sum);
        }
        return count;
    }""",
 brute="""
    public long countBinarySum(int[] bits, int goal) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {              // count the on switches of every run again
            int on = 0;
            for (int j = i; j < bits.length; j++) {
                on += bits[j];
                if (on == goal) count++;
            }
        }
        return count;
    }""")

prob(slug="count-k-odd-subarrays", stage=1, title="Runs With k Odd Readings", difficulty="Medium",
 whats="Same as Count Sum K once you transform first: odd becomes 1 and even becomes 0, so “exactly k odd readings” turns into “sum k”.",
 f=fn("countWithKOdd", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A meter logs a reading each minute, and a run of minutes is called **interesting** when exactly `k` of its readings are odd numbers.

Return how many contiguous runs are interesting.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^5", "1 <= k <= nums.length"],
 hints=["Does the actual size of a reading matter here, or only one fact about it?",
        "If you replaced every reading by 0 or 1, which earlier rung would this become?",
        "What should the running total mean once you have made that swap?"],
 trigger="“Exactly k items with a property” → map the property to 1, everything else to 0, then count runs with sum k.",
 examples=[([[1, 2, 3], 1], 4, "The runs 1 | 1,2 | 2,3 | 3 each hold exactly one odd reading."),
           ([[2, 4], 1], 0, "Nothing is odd."),
           ([[1, 1], 2], 1, "")],
 tests=[[[1], 1], [[2], 1], [[1, 1, 1], 1], [[1, 1, 1], 3], [[2, 2, 2], 1], [[1, 2, 1, 2, 1], 2]],
 gen=[{"seed": 2601, "count": 1, "args": [arr(200000, 1, 100000), I(1, 200000)]},
      {"seed": 2602, "count": 1, "args": [arr(200000, 1, 100000), K(1)]},
      {"seed": 2603, "count": 1, "args": [arr(200000, 1, 2), I(1, 1000)]},
      {"seed": 2604, "count": 1, "args": [arr(200000, 2, 2), K(1)]}],
 # fixed lengths, so every k drawn really satisfies k <= nums.length
 cross=[{"seed": 261, "count": 120, "args": [arr(12, 1, 9), I(1, 12)]},
        {"seed": 262, "count": 80, "args": [arr(6, 1, 4), I(1, 6)]},
        {"seed": 263, "count": 50, "args": [arr(2, 1, 3), I(1, 2)]}],
 ref="""
    public long countWithKOdd(int[] nums, int k) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int odd = 0;
        for (int value : nums) {
            odd += value & 1;                                // the only thing that matters about a reading
            count += seen.getOrDefault(odd - k, 0L);
            seen.merge(odd, 1L, Long::sum);
        }
        return count;
    }""",
 brute="""
    public long countWithKOdd(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {              // count the odd readings of every run again
            int odd = 0;
            for (int j = i; j < nums.length; j++) {
                if (nums[j] % 2 != 0) odd++;
                if (odd == k) count++;
            }
        }
        return count;
    }""")

prob(slug="count-odd-sum-subarrays", stage=1, title="Runs With an Odd Total", difficulty="Medium",
 whats="Same parity counting as Even Sum Subarrays, except the two running totals now have to be of OPPOSITE parity.",
 f=fn("countOddSums", "long", ("int[]", "nums")),
 statement="""
A quiz awards or deducts points per round, and a run of rounds counts as **lopsided** when its points add up to an odd number.

Return how many contiguous runs are lopsided.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4"],
 hints=["A run's total is one running total minus another. When is such a difference odd?",
        "So you do not need the running totals themselves — what do you need instead?",
        "If you know how many running totals are even and how many are odd, how many pairs give an odd difference?"],
 trigger="“Odd / even total over a run” → count the running totals of each parity and pair them off.",
 examples=[([[1, 2]], 2, "The runs 1 and 1,2 total 1 and 3."),
           ([[2, 4]], 0, "Every total is even."),
           ([[1, 1, 1]], 4, "")],
 tests=[[[1]], [[2]], [[1, 1]], [[-1, -1, -1]], [[0, 0, 0]], [[3, -2, 5, 4]]],
 gen=[{"seed": 2701, "count": 1, "args": [arr(200000, -10000, 10000)]},
      {"seed": 2702, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 2703, "count": 1, "args": [arr(200000, 2, 2)]},
      {"seed": 2704, "count": 1, "args": [arr(200000, -3, 3)]}],
 cross=[{"seed": 271, "count": 150, "args": [arrr(1, 12, -9, 9)]},
        {"seed": 272, "count": 100, "args": [arrr(1, 6, -2, 2)]}],
 ref="""
    public long countOddSums(int[] nums) {
        long[] byParity = {1, 0};                            // the empty prefix totals 0, which is even
        int parity = 0;
        for (int value : nums) {
            parity ^= value & 1;
            byParity[parity]++;
        }
        return byParity[0] * byParity[1];                    // every even prefix pairs with every odd one
    }""",
 brute="""
    public long countOddSums(int[] nums) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {              // add up every run again and look at its total
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (Math.abs(sum % 2) == 1) count++;
            }
        }
        return count;
    }""")

prob(slug="equal-zeros-ones-count", stage=1, title="Count the Even Splits", difficulty="Medium",
 whats="Same ±1 transform as Balanced Moves, but COUNT the balanced stretches instead of measuring the longest, so the map holds counts again.",
 f=fn("countEqual01", "long", ("int[]", "bits")),
 statement="""
A production line marks each item as faulty (`0`) or sound (`1`). A run of items is **even** when it holds as many faulty items as sound ones.

Return how many contiguous runs are even.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits[i] is 0 or 1"],
 hints=["“Equally many of each” is awkward to count directly. What could you add up instead so that it becomes one number?",
        "If a sound item counts as +1 and a faulty one as −1, what is true of an even run?",
        "Which earlier rung counted runs adding to zero?"],
 trigger="“Equally many of two kinds” → count one as +1 and the other as −1, then count runs summing to zero.",
 examples=[([[0, 1]], 1, "One faulty item and one sound one."),
           ([[0, 1, 0]], 2, "The first two items, and the last two."),
           ([[1, 1]], 0, "")],
 tests=[[[0]], [[1]], [[1, 0]], [[0, 0, 1, 1]], [[1, 1, 1, 1]], [[0, 1, 1, 0, 1, 0]]],
 gen=[{"seed": 2801, "count": 1, "args": [bits(200000)]},
      {"seed": 2802, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 2803, "count": 1, "args": [arr(200000, 0, 0)]},
      {"seed": 2804, "count": 1, "args": [bits(199999)]}],
 cross=[{"seed": 281, "count": 150, "args": [bitsr(1, 12)]},
        {"seed": 282, "count": 100, "args": [bitsr(1, 6)]}],
 ref="""
    public long countEqual01(int[] bits) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int balance = 0;
        for (int value : bits) {
            balance += value == 1 ? 1 : -1;
            count += seen.getOrDefault(balance, 0L);         // every earlier equal balance closes an even run
            seen.merge(balance, 1L, Long::sum);
        }
        return count;
    }""",
 brute="""
    public long countEqual01(int[] bits) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {              // count both kinds in every run again
            int zeros = 0, ones = 0;
            for (int j = i; j < bits.length; j++) {
                if (bits[j] == 0) zeros++;
                else ones++;
                if (zeros == ones) count++;
            }
        }
        return count;
    }""")

prob(slug="longest-balanced-letters", stage=1, title="Longest Balanced Spell", difficulty="Medium",
 whats="Same ±1 transform and first-position map as Balanced Moves, with vowels counting +1 and consonants −1.",
 f=fn("longestBalanced", "int", ("String", "s")),
 statement="""
A word game scores a spell by its letters. A stretch of the spell is **balanced** when it contains as many vowels (`a`, `e`, `i`, `o`, `u`) as consonants.

Return the length of the longest balanced stretch, or `0` if there is none.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["How would you turn “as many vowels as consonants” into a single running number?",
        "Once it is a running number, which earlier rung is this exactly?",
        "For the longest stretch, which occurrence of a repeated running value do you want?"],
 trigger="“As many of one kind as the other” → +1 and −1, then the longest stretch summing to zero.",
 examples=[(["ab"], 2, "One vowel and one consonant."),
           (["bcd"], 0, "There is no vowel at all."),
           (["abeg"], 4, "Two vowels and two consonants across the whole spell.")],
 tests=[["a"], ["b"], ["ae"], ["abba"], ["aeiou"], ["zzaezz"]],
 gen=[{"seed": 2901, "count": 1, "args": [S(200000, "abcdefghijklmnopqrstuvwxyz")]},
      {"seed": 2902, "count": 1, "args": [S(200000, "ab")]},
      {"seed": 2903, "count": 1, "args": [S(200000, "bcd")]},
      {"seed": 2904, "count": 1, "args": [S(200000, "aeioubcdf")]}],
 cross=[{"seed": 291, "count": 150, "args": [Sr(1, 12, "aeb")]},
        {"seed": 292, "count": 100, "args": [Sr(1, 6, "abc")]}],
 ref="""
    public int longestBalanced(String s) {
        Map<Integer, Integer> firstAt = new HashMap<>();
        firstAt.put(0, -1);
        int balance = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            balance += "aeiou".indexOf(s.charAt(i)) >= 0 ? 1 : -1;
            Integer seen = firstAt.get(balance);
            if (seen == null) firstAt.put(balance, i);
            else best = Math.max(best, i - seen);
        }
        return best;
    }""",
 brute="""
    public int longestBalanced(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {               // count both kinds in every stretch again
            int vowels = 0, consonants = 0;
            for (int j = i; j < s.length(); j++) {
                if ("aeiou".indexOf(s.charAt(j)) >= 0) vowels++;
                else consonants++;
                if (vowels == consonants) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

# ============================== Stage 2: 2D prefix ==============================
prob(slug="row-range-queries", stage=2, title="Sums Along One Row", difficulty="Easy",
 whats="A bridge to Grid Region Sums: one 1D prefix per row already answers questions about a single row's segment.",
 f=fn("rowSegmentSums", "long[]", ("int[][]", "grid"), ("int[][]", "queries")),
 statement="""
A spreadsheet holds a grid of numbers. Each question `queries[j] = [r, c1, c2]` asks for the total of row `r` from column `c1` to column `c2`, both ends included.

Return an array `answer` where `answer[j]` is that total.
""", constraints=["1 <= rows, cols", "rows * cols <= 2.5 * 10^5", "1 <= queries.length <= 10^5",
                  "-10^4 <= grid[r][c] <= 10^4", "0 <= r < rows", "0 <= c1 <= c2 < cols"],
 hints=["Every question stays inside one row. Does a question about row 3 tell you anything about row 4?",
        "What would you build for a single row, if every question were about that row?",
        "How many of those do you need, and when should you build them?"],
 trigger="“Range sums inside one row” → a prefix array per row, built once.",
 examples=[([[[1, 2, 3], [4, 5, 6]], [[0, 0, 2], [1, 1, 2]]], [6, 11], "The whole first row, then the last two of the second."),
           ([[[7]], [[0, 0, 0]]], [7], ""),
           ([[[-1, -2]], [[0, 0, 1], [0, 1, 1]]], [-3, -2], "")],
 tests=[[[[0]], [[0, 0, 0]]], [[[1, 1], [1, 1]], [[0, 0, 1], [1, 0, 1]]],
        [[[10000, 10000]], [[0, 0, 1]]], [[[1], [2], [3]], [[2, 0, 0], [0, 0, 0]]],
        [[[1, 2, 3, 4]], [[0, 1, 2]]], [[[-5, 5], [5, -5]], [[0, 0, 1], [1, 0, 1]]]],
 gen=[{"seed": 3001, "count": 1, "args": [matrix(5, 50000, -10000, 10000), row_ranges(100000, 0, True)]},
      {"seed": 3002, "count": 1, "args": [matrix(500, 500, -10000, 10000), row_ranges(100000, 0, True)]},
      {"seed": 3003, "count": 1, "args": [matrix(2, 100000, -10000, 10000), row_ranges(100000, 0, True)]}],
 cross=[{"seed": 301, "count": 150, "args": [matrix(3, 6, -20, 20), row_ranges(5, 0)]},
        {"seed": 302, "count": 100, "args": [matrix(2, 3, -5, 5), row_ranges(4, 0)]}],
 ref="""
    public long[] rowSegmentSums(int[][] grid, int[][] queries) {
        long[][] prefix = new long[grid.length][];
        for (int r = 0; r < grid.length; r++) {              // one prefix array per row, built once
            prefix[r] = new long[grid[r].length + 1];
            for (int c = 0; c < grid[r].length; c++) prefix[r][c + 1] = prefix[r][c] + grid[r][c];
        }
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++)
            answer[j] = prefix[queries[j][0]][queries[j][2] + 1] - prefix[queries[j][0]][queries[j][1]];
        return answer;
    }""",
 brute="""
    public long[] rowSegmentSums(int[][] grid, int[][] queries) {
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the segment again for every question
            long sum = 0;
            for (int c = queries[j][1]; c <= queries[j][2]; c++) sum += grid[queries[j][0]][c];
            answer[j] = sum;
        }
        return answer;
    }""")

prob(slug="count-marked-in-rect", stage=2, title="Count the Marked Cells", difficulty="Medium",
 whats="Same four-corner lookup as Grid Region Sums, but the prefix counts a yes/no property rather than adding values.",
 f=fn("countMarked", "int[]", ("char[][]", "grid"), ("int[][]", "queries")),
 statement="""
A seating plan marks each seat as taken (`'#'`) or free (`'.'`). Each question `queries[j] = [r1, c1, r2, c2]` names a block of seats by its top-left and bottom-right corners, both included.

Return an array `answer` where `answer[j]` is how many seats in block `j` are taken.
""", constraints=["1 <= rows, cols", "rows * cols <= 2.5 * 10^5",
                  "grid[r][c] is '#' or '.'", "1 <= queries.length <= 10^5",
                  "0 <= r1 <= r2 < rows", "0 <= c1 <= c2 < cols"],
 hints=["The cells hold letters, not numbers. What number could stand in for each one?",
        "Once every cell is a 0 or a 1, which earlier rung answers a rectangle question?",
        "Does anything about the four-corner formula change?"],
 trigger="“How many cells in this rectangle satisfy X?” → a 2D prefix over 1 for yes and 0 for no.",
 examples=[([["#.", "##"], [[0, 0, 1, 1], [0, 0, 0, 1]]], [3, 1], "Three seats are taken in the whole plan, one in the top row."),
           ([["."], [[0, 0, 0, 0]]], [0], ""),
           ([["##"], [[0, 1, 0, 1]]], [1], "")],
 tests=[[["#"], [[0, 0, 0, 0]]], [["..", ".."], [[0, 0, 1, 1]]], [["##", "##"], [[0, 0, 1, 1], [1, 1, 1, 1]]],
        [["#.#"], [[0, 0, 2], [0, 1, 1]]] if False else [["#.#"], [[0, 0, 0, 2], [0, 1, 0, 1]]],
        [["#", ".", "#"], [[0, 0, 2, 0]]], [[".#", "#."], [[0, 0, 0, 1], [1, 0, 1, 1]]]],
 gen=[{"seed": 3101, "count": 1, "args": [chars(500, 500), rects(100000, 0, True)]},
      {"seed": 3102, "count": 1, "args": [chars(5, 50000), rects(100000, 0, True)]},
      {"seed": 3103, "count": 1, "args": [chars(500, 500, "#"), rects(100000, 0, True)]}],
 cross=[{"seed": 311, "count": 150, "args": [chars(4, 5), rects(5, 0)]},
        {"seed": 312, "count": 100, "args": [chars(2, 3), rects(4, 0)]}],
 ref="""
    public int[] countMarked(char[][] grid, int[][] queries) {
        int rows = grid.length, cols = grid[0].length;
        int[][] prefix = new int[rows + 1][cols + 1];        // taken seats in the rectangle from the top-left
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                prefix[r + 1][c + 1] = prefix[r][c + 1] + prefix[r + 1][c] - prefix[r][c]
                        + (grid[r][c] == '#' ? 1 : 0);
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int r1 = queries[j][0], c1 = queries[j][1], r2 = queries[j][2], c2 = queries[j][3];
            answer[j] = prefix[r2 + 1][c2 + 1] - prefix[r1][c2 + 1] - prefix[r2 + 1][c1] + prefix[r1][c1];
        }
        return answer;
    }""",
 brute="""
    public int[] countMarked(char[][] grid, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk every cell of the block, for every question
            int taken = 0;
            for (int r = queries[j][0]; r <= queries[j][2]; r++)
                for (int c = queries[j][1]; c <= queries[j][3]; c++)
                    if (grid[r][c] == '#') taken++;
            answer[j] = taken;
        }
        return answer;
    }""")

prob(slug="best-k-square", stage=2, title="Best Square Block", difficulty="Medium",
 whats="Best K Window in two dimensions, and a bridge to Largest Square Budget: each k by k block's total is one four-corner lookup.",
 f=fn("bestSquareSum", "long", ("int[][]", "grid"), ("int", "k")),
 statement="""
A survey grid gives the mineral yield of each plot, which can be negative where clearing costs more than it returns. A mining licence covers one square block of `k` by `k` plots.

Return the largest total yield such a block can cover.
""", constraints=["1 <= rows, cols", "rows * cols <= 2.5 * 10^5", "1 <= k <= min(rows, cols)",
                  "-10^4 <= grid[r][c] <= 10^4"],
 hints=["How many k by k blocks are there, and what do you need from each one?",
        "In one dimension, a window's total was the difference of two prefix values. What is the two-dimensional version?",
        "Does the sign of the values change which blocks you have to look at?"],
 trigger="“Best fixed-size block in a grid” → a 2D prefix, then one lookup per block.",
 examples=[([[[1, 2], [3, 4]], 2], 10, "The only two by two block covers everything."),
           ([[[1, 2], [3, 4]], 1], 4, "A single plot, so the best one on its own."),
           ([[[-1, -2], [-3, -4]], 1], -1, "Every plot loses money, so take the least bad.")],
 tests=[[[[5]], 1], [[[1, 1], [1, 1]], 2], [[[0, 0], [0, 0]], 1],
        [[[1, -10], [-10, 1]], 2], [[[2, 2, 2], [2, 2, 2], [2, 2, 2]], 2], [[[-5, 4], [4, -5]], 1]],
 gen=[{"seed": 3201, "count": 1, "args": [matrix(500, 500, -10000, 10000), I(1, 500)]},
      {"seed": 3202, "count": 1, "args": [matrix(500, 500, -10000, 10000), K(200)]},
      {"seed": 3203, "count": 1, "args": [matrix(500, 500, 1, 10000), K(250)]},
      {"seed": 3204, "count": 1, "args": [matrix(250, 1000, -10000, 10000), K(120)]}],
 cross=[{"seed": 321, "count": 150, "args": [matrix(4, 5, -20, 20), I(1, 4)]},
        {"seed": 322, "count": 100, "args": [matrix(3, 3, -9, 9), I(1, 3)]}],
 ref="""
    public long bestSquareSum(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        long[][] prefix = new long[rows + 1][cols + 1];
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                prefix[r + 1][c + 1] = prefix[r][c + 1] + prefix[r + 1][c] - prefix[r][c] + grid[r][c];
        long best = Long.MIN_VALUE;
        for (int r = 0; r + k <= rows; r++)
            for (int c = 0; c + k <= cols; c++)              // one lookup per block, whatever k is
                best = Math.max(best, prefix[r + k][c + k] - prefix[r][c + k] - prefix[r + k][c] + prefix[r][c]);
        return best;
    }""",
 brute="""
    public long bestSquareSum(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        long best = Long.MIN_VALUE;
        for (int r = 0; r + k <= rows; r++)
            for (int c = 0; c + k <= cols; c++) {            // add every cell of every block again
                long sum = 0;
                for (int dr = 0; dr < k; dr++)
                    for (int dc = 0; dc < k; dc++) sum += grid[r + dr][c + dc];
                best = Math.max(best, sum);
            }
        return best;
    }""")

# ============================== Stage 3: difference arrays ==============================
prob(slug="coverage-at-least-k", stage=3, title="Painted at Least k Times", difficulty="Easy",
 whats="Same difference array as Range Add Updates, but instead of returning the counts you ask how many positions reached k.",
 f=fn("coveredAtLeastK", "int", ("int", "n"), ("int[][]", "paints"), ("int", "k")),
 statement="""
A fence has `n` planks numbered `0` to `n − 1`. Each pass of the sprayer `paints[j] = [l, r]` coats planks `l` to `r`, both included.

Return how many planks end up with at least `k` coats.
""", constraints=["1 <= n <= 2 * 10^5", "1 <= paints.length <= 2 * 10^5", "0 <= l <= r < n",
                  "1 <= k <= paints.length"],
 hints=["Coating each plank of each range one at a time is too slow. What could you record at just the two ends of a range?",
        "Once every range is recorded that way, how do you recover how many coats a plank actually has?",
        "What do you do with those counts to get the answer?"],
 trigger="“Many overlapping ranges, then a question about the totals” → mark both ends, prefix sum, then read off.",
 examples=[([5, [[0, 2], [1, 3]], 2], 2, "Planks 1 and 2 are coated by both passes."),
           ([3, [[0, 2]], 1], 3, "One pass coats everything."),
           ([4, [[0, 0], [2, 3]], 2], 0, "No plank is coated twice.")],
 tests=[[1, [[0, 0]], 1], [2, [[0, 1], [0, 1]], 2], [3, [[0, 0], [1, 1], [2, 2]], 1],
        [3, [[0, 2], [0, 2], [0, 2]], 3], [5, [[1, 3]], 1], [4, [[0, 1], [1, 2], [2, 3]], 2]],
 gen=[{"seed": 3301, "count": 1, "args": [K(200000), ranges(200000, 0, True), I(1, 200000)]},
      {"seed": 3302, "count": 1, "args": [K(200000), ranges(200000, 0, True), K(1)]},
      {"seed": 3303, "count": 1, "args": [K(200000), ranges(200000, 0), I(1, 10)]},
      {"seed": 3304, "count": 1, "args": [K(200000), ranges(200000, 0, True), K(200000)]}],
 cross=[{"seed": 331, "count": 150, "args": [I(1, 10), ranges(5, 0), I(1, 5)]},
        {"seed": 332, "count": 100, "args": [I(1, 5), ranges(3, 0), I(1, 3)]}],
 ref="""
    public int coveredAtLeastK(int n, int[][] paints, int k) {
        int[] delta = new int[n + 1];
        for (int[] paint : paints) {
            delta[paint[0]]++;                               // one coat starts here
            delta[paint[1] + 1]--;                           // and stops just past here
        }
        int coats = 0, covered = 0;
        for (int i = 0; i < n; i++) {
            coats += delta[i];
            if (coats >= k) covered++;
        }
        return covered;
    }""",
 brute="""
    public int coveredAtLeastK(int n, int[][] paints, int k) {
        int[] coats = new int[n];
        for (int[] paint : paints)                           // coat every plank of every range, one at a time
            for (int i = paint[0]; i <= paint[1]; i++) coats[i]++;
        int covered = 0;
        for (int c : coats) if (c >= k) covered++;
        return covered;
    }""")

prob(slug="min-meeting-rooms", stage=3, title="How Many Rooms Are Needed", difficulty="Medium",
 whats="Same peak-overlap question as Peak Visitors, but the times are far too large for an array, so sort the +1 and −1 events instead.",
 f=fn("minRooms", "int", ("int[][]", "meetings")),
 statement="""
A company books meetings as `[start, end]`, where a meeting occupies its room from `start` until just before `end`: a room freed at time 7 can host a meeting that starts at 7.

Return the fewest rooms needed so that no two meetings share one.
""", constraints=["1 <= meetings.length <= 2 * 10^5", "0 <= start < end <= 10^9"],
 hints=["How many rooms are in use at one instant, and what does the answer have to do with that?",
        "Peak Visitors marked every minute in an array. Why can that not work here?",
        "You only care about the moments when the count changes. Which moments are those?"],
 trigger="“Peak overlap with huge times” → sort the start and end events instead of filling an array.",
 examples=[([[[1, 4], [2, 5], [7, 9]]], 2, "The first two overlap between 2 and 4; the third is alone."),
           ([[[1, 2], [2, 3]]], 1, "The first meeting is over by the time the second begins."),
           ([[[5, 6]]], 1, "")],
 tests=[[[[0, 1]]], [[[0, 1], [0, 1]]], [[[0, 1000000000]]], [[[0, 2], [1, 3], [2, 4]]],
        [[[1, 10], [2, 3], [4, 5], [6, 7]]], [[[0, 1], [1, 2], [2, 3], [3, 4]]]],
 gen=[{"seed": 3401, "count": 1, "args": [intervals(200000, 1000000000)]},
      {"seed": 3402, "count": 1, "args": [intervals(200000, 1000000000, 1000)]},
      {"seed": 3403, "count": 1, "args": [intervals(200000, 1000, 100)]},
      {"seed": 3404, "count": 1, "args": [intervals(200000, 200000, 100000)]}],
 cross=[{"seed": 341, "count": 150, "args": [intervals(6, 14, 5)]},
        {"seed": 342, "count": 100, "args": [intervals(4, 8, 3)]}],
 ref="""
    public int minRooms(int[][] meetings) {
        int n = meetings.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = meetings[i][0];
            ends[i] = meetings[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int rooms = 0, busy = 0, closing = 0;
        for (int opening = 0; opening < n; opening++) {
            while (ends[closing] <= starts[opening]) {       // a room freed exactly now can be reused
                closing++;
                busy--;
            }
            busy++;
            rooms = Math.max(rooms, busy);
        }
        return rooms;
    }""",
 brute="""
    public int minRooms(int[][] meetings) {
        int rooms = 0;
        for (int[] at : meetings) {                          // count how many meetings cover each start time
            int busy = 0;
            for (int[] other : meetings) if (other[0] <= at[0] && at[0] < other[1]) busy++;
            rooms = Math.max(rooms, busy);
        }
        return rooms;
    }""")

prob(slug="brightest-position", stage=3, title="The Brightest Spot", difficulty="Medium",
 whats="A difference array with no array behind it: the coordinates are far too large, so keep only the positions where the brightness changes.",
 f=fn("brightestPosition", "long", ("int[][]", "lamps")),
 statement="""
Lamps are placed along a very long street. Lamp `lamps[i] = [pos, radius]` lights every whole position from `pos − radius` to `pos + radius`, both ends included.

Return the position lit by the most lamps. To make the answer unique, return the smallest such position.
""", constraints=["1 <= lamps.length <= 2 * 10^5", "-10^9 <= pos <= 10^9", "0 <= radius <= 10^9",
                  "positions can fall outside the range of an int, so use 64-bit arithmetic"],
 hints=["A lamp lights a range. What are the only two positions where its contribution changes?",
        "The street is far too long for one slot per position. What is there instead only a few of?",
        "Once the change points are in order, how do you walk them, and which one do you report on a tie?"],
 trigger="“Overlapping ranges on a huge line” → collect the change points, sort them, sweep.",
 examples=[([[[1, 2], [3, 1]]], 2, "The ranges −1 to 3 and 2 to 4 overlap from 2 to 3; 2 is the earlier of them."),
           ([[[0, 1], [4, 1]]], -1, "No position has two lamps, so the brightest is the earliest lit one."),
           ([[[5, 0]]], 5, "")],
 tests=[[[[0, 0]]], [[[0, 0], [0, 0]]], [[[-1000000000, 0], [1000000000, 0]]],
        [[[-5, 2], [-4, 1]]], [[[1000000000, 1000000000]]], [[[0, 3], [2, 1], [-2, 1]]]],
 gen=[{"seed": 3501, "count": 1, "args": [matrix(200000, 2, 0, 1000000000)]},
      {"seed": 3502, "count": 1, "args": [matrix(200000, 2, 0, 1000)]},
      {"seed": 3503, "count": 1, "args": [matrix(200000, 2, 0, 100000)]},
      {"seed": 3504, "count": 1, "args": [matrix(200000, 2, 0, 5)]}],
 cross=[{"seed": 351, "count": 150, "args": [matrix(6, 2, 0, 12)]},
        {"seed": 352, "count": 100, "args": [matrix(4, 2, 0, 5)]}],
 ref="""
    public long brightestPosition(int[][] lamps) {
        // one primitive per event: the position doubled, with the low bit set when the light stops here.
        // Packing it this way means Arrays.sort can sort longs directly instead of comparing pairs.
        long[] events = new long[2 * lamps.length];
        int at = 0;
        for (int[] lamp : lamps) {
            events[at++] = ((long) lamp[0] - lamp[1]) * 2;
            events[at++] = (((long) lamp[0] + lamp[1] + 1) * 2) | 1;
        }
        Arrays.sort(events);
        long lit = 0, best = 0, where = events[0] >> 1;
        for (int i = 0; i < events.length; ) {
            long position = events[i] >> 1;
            while (i < events.length && events[i] >> 1 == position)
                lit += (events[i++] & 1) == 0 ? 1 : -1;
            if (lit > best) {                                // strictly greater, so a tie keeps the earlier spot
                best = lit;
                where = position;
            }
        }
        return where;
    }""",
 brute="""
    public long brightestPosition(int[][] lamps) {
        // the brightest spot can be taken to start at some lamp's left edge, so test each of those
        long best = -1, where = 0;
        for (int[] candidate : lamps) {
            long position = (long) candidate[0] - candidate[1];
            long lit = 0;
            for (int[] lamp : lamps)
                if ((long) lamp[0] - lamp[1] <= position && position <= (long) lamp[0] + lamp[1]) lit++;
            if (lit > best || (lit == best && position < where)) {
                best = lit;
                where = position;
            }
        }
        return where;
    }""")

prob(slug="rect-add-updates", stage=3, title="Rectangle Add Updates", difficulty="Medium",
 whats="Stage 2 and stage 3 together: a two-dimensional difference array, where each rectangle touches four corners and two prefix passes rebuild the grid.",
 f=fn("apply2DAdds", "long[][]", ("int", "rows"), ("int", "cols"), ("int[][]", "updates")),
 statement="""
A heat map starts at zero everywhere, `rows` by `cols` in size. Each instruction `updates[j] = [r1, c1, r2, c2, v]` adds `v` to every cell in the rectangle with corners `(r1, c1)` and `(r2, c2)`, both included.

Return the finished grid.
""", constraints=["1 <= rows, cols", "rows * cols <= 10^5", "1 <= updates.length <= 10^5",
                  "0 <= r1 <= r2 < rows", "0 <= c1 <= c2 < cols", "-10^4 <= v <= 10^4"],
 hints=["In one dimension a range add needed two marks. How many corners does a rectangle need?",
        "After marking the corners, one prefix pass is not enough. What is the second pass over?",
        "Which corner marks cancel the overshoot, and what sign do they take?"],
 trigger="“Add to many rectangles, then read the grid” → a 2D difference array and two prefix passes.",
 examples=[([2, 3, [[0, 0, 1, 1, 5]]], [[5, 5, 0], [5, 5, 0]], "A single rectangle over the left two columns."),
           ([1, 1, [[0, 0, 0, 0, -2]]], [[-2]], ""),
           ([2, 2, [[0, 0, 0, 1, 1], [1, 1, 1, 1, 3]]], [[1, 1], [0, 3]], "")],
 tests=[[1, 1, [[0, 0, 0, 0, 0]]], [1, 3, [[0, 0, 0, 2, 1], [0, 1, 0, 1, 1]]],
        [3, 1, [[0, 0, 2, 0, 4]]], [2, 2, [[0, 0, 1, 1, 1], [0, 0, 1, 1, -1]]],
        [2, 3, [[0, 2, 1, 2, 7]]], [4, 2, [[1, 0, 2, 1, 10000]]]],
 gen=[{"seed": 3601, "count": 1, "args": [K(316), K(316), rect_updates(100000, 316, 316, -10000, 10000, True)]},
      {"seed": 3602, "count": 1, "args": [K(2), K(50000), rect_updates(100000, 2, 50000, -10000, 10000, True)]},
      {"seed": 3603, "count": 1, "args": [K(100000), K(1), rect_updates(100000, 100000, 1, -10000, 10000, True)]},
      {"seed": 3604, "count": 1, "args": [K(316), K(316), rect_updates(100000, 316, 316, -10000, 10000)]}],
 cross=[{"seed": 361, "count": 150, "args": [K(4), K(5), rect_updates(5, 4, 5, -9, 9)]},
        {"seed": 362, "count": 100, "args": [K(2), K(3), rect_updates(4, 2, 3, -5, 5)]}],
 ref="""
    public long[][] apply2DAdds(int rows, int cols, int[][] updates) {
        long[][] delta = new long[rows + 1][cols + 1];
        for (int[] u : updates) {
            int r1 = u[0], c1 = u[1], r2 = u[2], c2 = u[3], v = u[4];
            delta[r1][c1] += v;                              // four corners: the add, and the overshoot undone
            delta[r1][c2 + 1] -= v;
            delta[r2 + 1][c1] -= v;
            delta[r2 + 1][c2 + 1] += v;
        }
        long[][] grid = new long[rows][cols];
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {                 // one prefix pass across, one down, in the same sweep
                long up = r > 0 ? grid[r - 1][c] : 0;
                long left = c > 0 ? grid[r][c - 1] : 0;
                long corner = r > 0 && c > 0 ? grid[r - 1][c - 1] : 0;
                grid[r][c] = delta[r][c] + up + left - corner;
            }
        return grid;
    }""",
 brute="""
    public long[][] apply2DAdds(int rows, int cols, int[][] updates) {
        long[][] grid = new long[rows][cols];
        for (int[] u : updates)                              // add v to every cell of every rectangle
            for (int r = u[0]; r <= u[2]; r++)
                for (int c = u[1]; c <= u[3]; c++) grid[r][c] += u[4];
        return grid;
    }""")

# ============================== Stage 4: prefix of other operations ==============================
prob(slug="distinct-letters-queries", stage=4, title="Distinct Letters in a Range", difficulty="Medium",
 whats="Same per-position counting as Vowel Count Queries, but with 26 prefix arrays at once, so a range can be asked which letters it contains at all.",
 f=fn("distinctInRange", "int[]", ("String", "s"), ("int[][]", "queries")),
 statement="""
A DNA-style record is stored as a string of lowercase letters. Each question `queries[j] = [l, r]` asks how many **different** letters appear in `s[l..r]`, both ends included.

Return an array `answer` where `answer[j]` is that count.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters",
                  "1 <= queries.length <= 10^5", "0 <= l <= r < s.length"],
 hints=["Vowel Count Queries counted positions with one property. How many properties are there here?",
        "For a single letter, how would you tell whether it appears anywhere in l..r?",
        "How much work is one question once you can answer that for one letter?"],
 trigger="“Which of a small alphabet appears in this range?” → one prefix count per letter.",
 examples=[(["abca", [[0, 3], [1, 2]]], [3, 2], "The whole string uses a, b and c; the middle holds b and c."),
           (["aaa", [[0, 2]]], [1], ""),
           (["ab", [[0, 0], [1, 1]]], [1, 1], "")],
 tests=[["a", [[0, 0]]], ["ab", [[0, 1]]], ["aabb", [[1, 2]]],
        ["abcdefghijklmnopqrstuvwxyz", [[0, 25], [5, 5]]], ["zzzz", [[0, 3], [1, 1]]],
        ["abab", [[0, 3], [0, 1], [2, 2]]]],
 gen=[{"seed": 3701, "count": 1, "args": [S(200000, "abcdefghijklmnopqrstuvwxyz"), ranges(100000, 0, True)]},
      {"seed": 3702, "count": 1, "args": [S(200000, "ab"), ranges(100000, 0, True)]},
      {"seed": 3703, "count": 1, "args": [S(200000, "a"), ranges(100000, 0, True)]},
      {"seed": 3704, "count": 1, "args": [S(200000, "abcdefghijklmnopqrstuvwxyz"), ranges(100000, 0)]}],
 cross=[{"seed": 371, "count": 150, "args": [Sr(1, 12, "abc"), ranges(5, 0)]},
        {"seed": 372, "count": 100, "args": [Sr(1, 6, "ab"), ranges(4, 0)]}],
 ref="""
    public int[] distinctInRange(String s, int[][] queries) {
        int[][] seen = new int[26][s.length() + 1];          // how many of each letter in the first i positions
        for (int i = 0; i < s.length(); i++) {
            for (int letter = 0; letter < 26; letter++) seen[letter][i + 1] = seen[letter][i];
            seen[s.charAt(i) - 'a'][i + 1]++;
        }
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1], different = 0;
            for (int letter = 0; letter < 26; letter++)
                if (seen[letter][r + 1] > seen[letter][l]) different++;
            answer[j] = different;
        }
        return answer;
    }""",
 brute="""
    public int[] distinctInRange(String s, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the whole range again for every question
            boolean[] present = new boolean[26];
            for (int i = queries[j][0]; i <= queries[j][1]; i++) present[s.charAt(i) - 'a'] = true;
            int different = 0;
            for (boolean p : present) if (p) different++;
            answer[j] = different;
        }
        return answer;
    }""")

prob(slug="range-product-sign", stage=4, title="Sign of a Range Product", difficulty="Medium",
 whats="A product cannot be undone once a zero appears, but its SIGN can: prefix COUNTS of zeros and of negatives answer every range.",
 f=fn("rangeProductSign", "int[]", ("int[]", "nums"), ("int[][]", "queries")),
 statement="""
A ledger holds a factor for each day. Each question `queries[j] = [l, r]` asks only for the **sign** of the product of the factors from day `l` to day `r`, both included.

Return an array `answer` where `answer[j]` is `1` if that product is positive, `-1` if it is negative and `0` if it is zero.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4",
                  "1 <= queries.length <= 2 * 10^5", "0 <= l <= r < nums.length"],
 hints=["Multiplying a range out is hopeless, and dividing one prefix product by another breaks. Why exactly?",
        "What makes a product zero, and what makes it negative? Do you need the sizes of the numbers for either?",
        "Both of those are “how many in this range”, which you have already built before."],
 trigger="“Sign of a range product” → prefix counts of zeros and of negative factors.",
 examples=[([[2, -3, 0, 4], [[0, 1], [0, 2], [3, 3]]], [-1, 0, 1], "One negative factor, then a zero, then a lone positive."),
           ([[-1, -1], [[0, 1]]], [1], "Two negatives make a positive."),
           ([[0], [[0, 0]]], [0], "")],
 tests=[[[1], [[0, 0]]], [[-1], [[0, 0]]], [[0, 0], [[0, 1]]],
        [[-2, -2, -2], [[0, 2], [0, 1], [1, 1]]], [[5, 0, 5], [[0, 0], [1, 2], [0, 2]]],
        [[-1, 1, -1, 1], [[0, 3], [1, 2]]]],
 gen=[{"seed": 3801, "count": 1, "args": [arr(200000, -10000, 10000), ranges(200000, 0, True)]},
      {"seed": 3802, "count": 1, "args": [arr(200000, -1, 1), ranges(200000, 0, True)]},
      {"seed": 3803, "count": 1, "args": [arr(200000, 1, 10000), ranges(200000, 0, True)]},
      {"seed": 3804, "count": 1, "args": [arr(200000, -10000, -1), ranges(200000, 0)]}],
 cross=[{"seed": 381, "count": 150, "args": [arrr(1, 12, -3, 3), ranges(5, 0)]},
        {"seed": 382, "count": 100, "args": [arrr(1, 6, -2, 2), ranges(4, 0)]}],
 ref="""
    public int[] rangeProductSign(int[] nums, int[][] queries) {
        int n = nums.length;
        int[] zeros = new int[n + 1], negatives = new int[n + 1];
        for (int i = 0; i < n; i++) {
            zeros[i + 1] = zeros[i] + (nums[i] == 0 ? 1 : 0);
            negatives[i + 1] = negatives[i] + (nums[i] < 0 ? 1 : 0);
        }
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            if (zeros[r + 1] - zeros[l] > 0) answer[j] = 0;   // one zero decides the whole product
            else answer[j] = (negatives[r + 1] - negatives[l]) % 2 == 0 ? 1 : -1;
        }
        return answer;
    }""",
 brute="""
    public int[] rangeProductSign(int[] nums, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {            // walk the range again, tracking only the sign
            int sign = 1;
            for (int i = queries[j][0]; i <= queries[j][1]; i++) {
                if (nums[i] == 0) {
                    sign = 0;
                    break;
                }
                if (nums[i] < 0) sign = -sign;
            }
            answer[j] = sign;
        }
        return answer;
    }""")

prob(slug="palindrome-rearrange-queries", stage=4, title="Could This Range Be a Palindrome?", difficulty="Medium",
 whats="A bridge to Even Vowels Longest: the same parity mask, here over all 26 letters and compared between the two ends of a range.",
 f=fn("canRearrange", "boolean[]", ("String", "s"), ("int[][]", "queries")),
 statement="""
A puzzle magazine asks whether a stretch of letters could be shuffled into a word that reads the same both ways. Each question `queries[j] = [l, r]` asks about `s[l..r]`, both ends included.

Return an array `answer` where `answer[j]` says whether the letters of that stretch can be rearranged into a palindrome.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters",
                  "1 <= queries.length <= 2 * 10^5", "0 <= l <= r < s.length"],
 hints=["Forget the order: what has to be true of the letter counts for a palindrome to be possible?",
        "Do you need the counts themselves, or only something smaller about each one?",
        "How would you hold 26 of those facts in one value, and compare two positions of the string?"],
 trigger="“Can this range be rearranged into a palindrome?” → prefix parity masks, then count the set bits of their difference.",
 examples=[(["aabb", [[0, 3], [0, 2]]], [True, True], "aabb shuffles to abba, and aab to aba."),
           (["abc", [[0, 2]]], [False], "Three letters each appear once, which is one odd count too many."),
           (["x", [[0, 0]]], [True], "")],
 tests=[["a", [[0, 0]]], ["ab", [[0, 1]]], ["aa", [[0, 1]]],
        ["abcba", [[0, 4], [1, 3], [0, 1]]], ["zzzz", [[0, 3], [0, 2]]],
        ["abcdefghijklmnopqrstuvwxyz", [[0, 25], [3, 3]]]],
 gen=[{"seed": 3901, "count": 1, "args": [S(200000, "abcdefghijklmnopqrstuvwxyz"), ranges(200000, 0, True)]},
      {"seed": 3902, "count": 1, "args": [S(200000, "ab"), ranges(200000, 0, True)]},
      {"seed": 3903, "count": 1, "args": [S(200000, "a"), ranges(200000, 0, True)]},
      {"seed": 3904, "count": 1, "args": [S(200000, "abc"), ranges(200000, 0)]}],
 cross=[{"seed": 391, "count": 150, "args": [Sr(1, 12, "abc"), ranges(5, 0)]},
        {"seed": 392, "count": 100, "args": [Sr(1, 6, "ab"), ranges(4, 0)]}],
 ref="""
    public boolean[] canRearrange(String s, int[][] queries) {
        int[] mask = new int[s.length() + 1];                // bit per letter: 1 when its count so far is odd
        for (int i = 0; i < s.length(); i++) mask[i + 1] = mask[i] ^ (1 << (s.charAt(i) - 'a'));
        boolean[] answer = new boolean[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int odd = mask[queries[j][1] + 1] ^ mask[queries[j][0]];
            answer[j] = Integer.bitCount(odd) <= 1;          // at most one letter may sit in the middle
        }
        return answer;
    }""",
 brute="""
    public boolean[] canRearrange(String s, int[][] queries) {
        boolean[] answer = new boolean[queries.length];
        for (int j = 0; j < queries.length; j++) {           // count the letters of the range again, every time
            int[] count = new int[26];
            for (int i = queries[j][0]; i <= queries[j][1]; i++) count[s.charAt(i) - 'a']++;
            int odd = 0;
            for (int c : count) if (c % 2 == 1) odd++;
            answer[j] = odd <= 1;
        }
        return answer;
    }""")

prob(slug="count-all-even", stage=4, title="Count the All-Even Stretches", difficulty="Medium",
 whats="Same mask idea as Even Vowels Longest, but COUNT the stretches instead of measuring the longest, so the map holds how often each mask appeared.",
 f=fn("countAllEven", "long", ("String", "s")),
 statement="""
A tally sheet records events as letters `a` to `j`. A stretch of the sheet **balances** when every one of those letters appears an even number of times inside it, zero counting as even.

Return how many contiguous stretches balance.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of the letters 'a' to 'j'"],
 hints=["For one letter, what has to be true of its count at the two ends of a balancing stretch?",
        "Ten letters means ten such facts. How do you carry all of them in one value?",
        "Counting rather than measuring: what do you store against each value you have seen?"],
 trigger="“Every letter an even number of times” → a parity mask, with a count of how often each mask occurred.",
 examples=[(["aa"], 1, "Only the pair balances; a single a does not."),
           (["ab"], 0, "No stretch has both letters an even number of times."),
           (["aabb"], 3, "The two a's, the two b's, and the whole sheet.")],
 tests=[["a"], ["aa"], ["aaa"], ["abba"], ["abcabc"], ["jjjj"]],
 gen=[{"seed": 4001, "count": 1, "args": [S(200000, "abcdefghij")]},
      {"seed": 4002, "count": 1, "args": [S(200000, "ab")]},
      {"seed": 4003, "count": 1, "args": [S(200000, "a")]},
      {"seed": 4004, "count": 1, "args": [S(199999, "abc")]}],
 cross=[{"seed": 401, "count": 150, "args": [Sr(1, 12, "abc")]},
        {"seed": 402, "count": 100, "args": [Sr(1, 6, "ab")]}],
 ref="""
    public long countAllEven(String s) {
        long[] seen = new long[1024];                        // ten letters, so 1024 possible parity masks
        seen[0] = 1;
        int mask = 0;
        long count = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            count += seen[mask];                             // every earlier equal mask closes a balanced stretch
            seen[mask]++;
        }
        return count;
    }""",
 brute="""
    public long countAllEven(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {               // count all ten letters of every stretch again
            int[] tally = new int[10];
            for (int j = i; j < s.length(); j++) {
                tally[s.charAt(j) - 'a']++;
                boolean balanced = true;
                for (int t : tally) if (t % 2 != 0) balanced = false;
                if (balanced) count++;
            }
        }
        return count;
    }""")

# ============================== Stage 5: mixed review ==============================
prob(slug="balanced-ab-count", stage=5, title="As Many A's as B's", difficulty="Medium",
 whats="Mixed review: the same ±1 transform and map of counts as Count the Even Splits, with a third letter that simply leaves the balance alone.",
 f=fn("countBalancedAB", "long", ("String", "s")),
 statement="""
A referee logs each rally as `'a'` (a point to A), `'b'` (a point to B) or `'c'` (a let, which scores nothing).

Return how many contiguous stretches of the log give A and B the same number of points.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of the letters 'a', 'b' and 'c'"],
 hints=["What single running number could capture “A is this far ahead”?",
        "What should a let do to that number?",
        "Two positions where that number is the same say what about the rallies between them?"],
 trigger="“Equally many of two things, a third irrelevant” → ±1 and 0, then count the repeats of each running total.",
 examples=[(["ab"], 1, "One point each."),
           (["acb"], 2, "The whole log, and the let on its own."),
           (["aab"], 1, "")],
 tests=[["a"], ["c"], ["cc"], ["abab"], ["aabb"], ["cacbc"]],
 gen=[{"seed": 4101, "count": 1, "args": [S(200000, "abc")]},
      {"seed": 4102, "count": 1, "args": [S(200000, "c")]},
      {"seed": 4103, "count": 1, "args": [S(200000, "ab")]},
      {"seed": 4104, "count": 1, "args": [S(200000, "aabbc")]}],
 cross=[{"seed": 411, "count": 150, "args": [Sr(1, 12, "abc")]},
        {"seed": 412, "count": 100, "args": [Sr(1, 6, "abc")]}],
 ref="""
    public long countBalancedAB(String s) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int lead = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == 'a') lead++;
            else if (c == 'b') lead--;                       // a let leaves the lead exactly where it was
            count += seen.getOrDefault(lead, 0L);
            seen.merge(lead, 1L, Long::sum);
        }
        return count;
    }""",
 brute="""
    public long countBalancedAB(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {               // count both players' points in every stretch again
            int a = 0, b = 0;
            for (int j = i; j < s.length(); j++) {
                if (s.charAt(j) == 'a') a++;
                else if (s.charAt(j) == 'b') b++;
                if (a == b) count++;
            }
        }
        return count;
    }""")

prob(slug="min-flips-sorted", stage=5, title="Tidy the Switch Row", difficulty="Medium",
 whats="Mixed review: the split walk of Good Split Points again — for every cut, the 1s on the left plus the 0s on the right.",
 f=fn("minFlipsToSorted", "int", ("String", "bits")),
 statement="""
A row of switches is written as a string of `'0'` and `'1'`. The row is **tidy** when every `0` comes before every `1`; a row of all `0`s or all `1`s is tidy too.

Return the fewest switches that have to be flipped to make the row tidy.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits consists of the characters '0' and '1'"],
 hints=["A tidy row is described by one number. Which?",
        "Once you fix where the 0s stop and the 1s begin, which switches are in the wrong place?",
        "As that boundary slides along, what do the two counts do?"],
 trigger="“Make it all X then all Y” → try every boundary with a count from each side.",
 examples=[(["010"], 1, "Flipping the middle switch leaves 000, which is tidy."),
           (["000"], 0, "Already tidy."),
           (["10"], 1, "")],
 tests=[["0"], ["1"], ["01"], ["1100"], ["0101"], ["111000"]],
 gen=[{"seed": 4201, "count": 1, "args": [S(200000, "01")]},
      {"seed": 4202, "count": 1, "args": [S(200000, "0")]},
      {"seed": 4203, "count": 1, "args": [S(200000, "1")]},
      {"seed": 4204, "count": 1, "args": [S(199999, "01")]}],
 cross=[{"seed": 421, "count": 150, "args": [Sr(1, 12, "01")]},
        {"seed": 422, "count": 100, "args": [Sr(1, 6, "01")]}],
 ref="""
    public int minFlipsToSorted(String bits) {
        int zerosRight = 0;
        for (int i = 0; i < bits.length(); i++) if (bits.charAt(i) == '0') zerosRight++;
        int onesLeft = 0, best = zerosRight;                  // the cut before everything: flip every 0
        for (int i = 0; i < bits.length(); i++) {
            if (bits.charAt(i) == '0') zerosRight--;
            else onesLeft++;
            best = Math.min(best, onesLeft + zerosRight);
        }
        return best;
    }""",
 brute="""
    public int minFlipsToSorted(String bits) {
        int n = bits.length();
        int[] onesBefore = new int[n + 1], zerosFrom = new int[n + 1];   // both sides read off full arrays
        for (int i = 0; i < n; i++) onesBefore[i + 1] = onesBefore[i] + (bits.charAt(i) == '1' ? 1 : 0);
        for (int i = n - 1; i >= 0; i--) zerosFrom[i] = zerosFrom[i + 1] + (bits.charAt(i) == '0' ? 1 : 0);
        int best = Integer.MAX_VALUE;
        for (int cut = 0; cut <= n; cut++) best = Math.min(best, onesBefore[cut] + zerosFrom[cut]);
        return best;
    }""")

prob(slug="updates-then-queries", stage=5, title="Adjust, Then Total", difficulty="Medium",
 whats="Mixed review: Range Add Updates to build the array, then Range Sum Queries on top of it — a difference array, then a prefix sum of the result.",
 f=fn("updatesThenQueries", "long[]", ("int", "n"), ("int[][]", "updates"), ("int[][]", "queries")),
 statement="""
A stock sheet has `n` lines, all starting at zero. First every instruction `updates[j] = [l, r, v]` adds `v` to lines `l` to `r`, both included. Only then is each question `queries[j] = [l, r]` asked, for the total of lines `l` to `r`.

Return an array `answer` where `answer[j]` is the answer to question `j`.
""", constraints=["1 <= n <= 2 * 10^5", "1 <= updates.length <= 2 * 10^5", "1 <= queries.length <= 2 * 10^5",
                  "0 <= l <= r < n", "-10^4 <= v <= 10^4"],
 hints=["The instructions all come before the questions. Does that let you treat them as two separate jobs?",
        "Which earlier rung writes to ranges, and which one reads from them?",
        "What do you have to build between the two, and how many passes is that?"],
 trigger="“Range writes, then range reads” → a difference array to settle the values, then prefix sums over them.",
 examples=[([3, [[0, 1, 5]], [[0, 2]]], [10], "The lines end as 5, 5, 0."),
           ([1, [[0, 0, -2]], [[0, 0]]], [-2], ""),
           ([4, [[0, 3, 1], [1, 2, 2]], [[1, 2], [0, 0]]], [6, 1], "The lines end as 1, 3, 3, 1.")],
 tests=[[1, [[0, 0, 0]], [[0, 0]]], [2, [[0, 1, 1], [0, 1, -1]], [[0, 1]]],
        [3, [[0, 0, 7]], [[1, 2], [0, 0]]], [5, [[1, 3, 2]], [[0, 4], [2, 2]]],
        [2, [[0, 0, 10000], [1, 1, 10000]], [[0, 1]]], [4, [[0, 1, 3], [2, 3, -3]], [[0, 3]]]],
 gen=[{"seed": 4301, "count": 1, "args": [K(200000), updates(200000, 0, -10000, 10000, True), ranges(200000, 0, True)]},
      {"seed": 4302, "count": 1, "args": [K(200000), updates(200000, 0, -10000, 10000), ranges(200000, 0, True)]},
      {"seed": 4303, "count": 1, "args": [K(200000), updates(200000, 0, 1, 1, True), ranges(200000, 0, True)]},
      {"seed": 4304, "count": 1, "args": [K(100000), updates(200000, 0, -10000, 10000, True), ranges(200000, 0)]}],
 cross=[{"seed": 431, "count": 150, "args": [I(1, 10), updates(4, 0, -5, 5), ranges(4, 0)]},
        {"seed": 432, "count": 100, "args": [I(1, 5), updates(3, 0, -3, 3), ranges(3, 0)]}],
 ref="""
    public long[] updatesThenQueries(int n, int[][] updates, int[][] queries) {
        long[] delta = new long[n + 1];
        for (int[] u : updates) {
            delta[u[0]] += u[2];
            delta[u[1] + 1] -= u[2];
        }
        long[] prefix = new long[n + 1];                     // settle the lines, then total them, in one sweep
        long value = 0;
        for (int i = 0; i < n; i++) {
            value += delta[i];
            prefix[i + 1] = prefix[i] + value;
        }
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++)
            answer[j] = prefix[queries[j][1] + 1] - prefix[queries[j][0]];
        return answer;
    }""",
 brute="""
    public long[] updatesThenQueries(int n, int[][] updates, int[][] queries) {
        long[] line = new long[n];
        for (int[] u : updates)                              // apply each instruction line by line
            for (int i = u[0]; i <= u[1]; i++) line[i] += u[2];
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // then add each range up again
            long sum = 0;
            for (int i = queries[j][0]; i <= queries[j][1]; i++) sum += line[i];
            answer[j] = sum;
        }
        return answer;
    }""")

prob(slug="circular-range-sums", stage=5, title="Totals Round a Ring", difficulty="Medium",
 whats="Mixed review: Range Sum Queries once more, except a question that runs off the end carries on from the start, so it is two ranges added together.",
 f=fn("circularRangeSums", "long[]", ("int[]", "nums"), ("int[][]", "queries")),
 statement="""
Sensors are mounted in a ring, their readings stored in `nums`. Each question `queries[j] = [l, r]` asks for the total of the readings met by walking round the ring from `l` to `r`, both included — so if `l` is greater than `r` the walk passes the last sensor and carries on at the first.

Return an array `answer` where `answer[j]` is that total.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= queries.length <= 2 * 10^5",
                  "-10^4 <= nums[i] <= 10^4", "0 <= l < nums.length", "0 <= r < nums.length"],
 hints=["When l is at most r, which earlier rung is this exactly?",
        "When l is greater than r, which sensors does the walk actually cover?",
        "Can you describe that set as one range, or as two?"],
 trigger="“A range that wraps round the end” → split it into the tail and the head, and add the two.",
 examples=[([[1, 2, 3], [[2, 0]]], [4], "The walk takes the 3 at the end and then the 1 at the start."),
           ([[1, 2, 3], [[0, 2], [1, 1]]], [6, 2], ""),
           ([[5], [[0, 0]]], [5], "")],
 tests=[[[1], [[0, 0]]], [[1, 2], [[1, 0]]], [[1, 2], [[0, 1]]],
        [[1, 2, 3, 4], [[3, 1], [2, 2], [0, 3]]], [[-1, -2, -3], [[2, 1]]],
        [[10000, -10000], [[1, 0], [0, 0]]]],
 gen=[{"seed": 4401, "count": 1, "args": [arr(200000, -10000, 10000), matrix(200000, 2, 0, 199999)]},
      {"seed": 4402, "count": 1, "args": [arr(200000, 7, 7), matrix(200000, 2, 0, 199999)]},
      {"seed": 4403, "count": 1, "args": [arr(200000, -10000, 10000), ranges(200000, 0, True)]},
      {"seed": 4404, "count": 1, "args": [arr(199999, -10000, 10000), matrix(200000, 2, 0, 199998)]}],
 cross=[{"seed": 441, "count": 150, "args": [arrr(1, 12, -20, 20), matrix(5, 2, 0, 0)]},
        {"seed": 442, "count": 100, "args": [arr(8, -9, 9), matrix(5, 2, 0, 7)]},
        {"seed": 443, "count": 60, "args": [arr(3, -5, 5), matrix(4, 2, 0, 2)]}],
 ref="""
    public long[] circularRangeSums(int[] nums, int[][] queries) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1];
            if (l <= r) answer[j] = prefix[r + 1] - prefix[l];
            else answer[j] = prefix[n] - prefix[l] + prefix[r + 1];   // the tail, then the head
        }
        return answer;
    }""",
 brute="""
    public long[] circularRangeSums(int[] nums, int[][] queries) {
        int n = nums.length;
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the ring again for every question
            int l = queries[j][0], r = queries[j][1];
            int steps = (r - l + n) % n + 1;
            long sum = 0;
            for (int step = 0; step < steps; step++) sum += nums[(l + step) % n];
            answer[j] = sum;
        }
        return answer;
    }""")


# ---------------------------------------------------------------- writing and renumbering
ORDER_LINE = re.compile(r'^ "order": \d+,$', re.M)

def write_new(d, p, order):
    meta = {"slug": p["slug"], "topic": "prefix-sum", "stage": p["stage"], "order": order, "title": p["title"],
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
            f.write("import java.util.*;\n\nclass Solution {" + body.rstrip() + "\n}\n")
    tests = {"examples": [{"input": a, "output": o, **({"explanation": e} if e else {})} for a, o, e in p["examples"]],
             "tests": [{"input": t} for t in p["tests"]],
             "generated": p["gen"], "crosscheck": p["cross"]}
    with open(os.path.join(d, "tests.json"), "w", encoding="utf-8") as f:
        json.dump(tests, f, ensure_ascii=False, separators=(",", ":"))

def set_order(path, order):
    """Rewrite only the order line of an existing problem.json, leaving every other byte alone."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    fixed, found = ORDER_LINE.subn(' "order": %d,' % order, text, count=1)
    if found != 1:
        raise SystemExit("could not find the order line in " + path)
    if fixed != text:
        with open(path, "w", encoding="utf-8", newline="") as f:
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
