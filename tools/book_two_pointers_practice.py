"""Practice expansion for the Two Pointers problem book: +26 rungs, then the whole book is renumbered.

Run:  python3 tools/book_two_pointers_practice.py

The 24 problems the book already had are NOT regenerated - user progress is keyed by slug, so their slug,
statement, solutions and tests must stay exactly as they are. For those this script changes two things only:
the `"order"` line of problem.json (a targeted line rewrite done on BYTES, so the file's CRLF endings and every
other byte survive untouched) and the NN- prefix of the directory.

New rungs are inserted at the positions below and come in four kinds: TWIN (same idea, new disguise), BRIDGE (a
smaller step before a harder rung), NEW (a pattern the book did not have) and REVIEW (stage 5, whose statements
say nothing about which idea applies). Every new whatsNew names the earlier rung it repeats or extends - that
link is the point of the expansion.
"""
import json, os, re, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "two-pointers")

# ---------------------------------------------------------------- the whole book, in final order
BOOK = [
    (0, ["reverse-in-place", "reverse-vowels", "clean-palindrome", "first-mismatch", "sorted-squares",
         "pair-in-sorted", "count-pairs-exact-sum", "closest-pair-sum", "one-delete-palindrome",
         "count-pairs-below", "count-pairs-in-range", "k-closest-values"]),
    (1, ["remove-value", "remove-range", "dedupe-sorted", "dedupe-at-most-two", "dedupe-at-most-k",
         "zeros-to-end", "squash-spaces", "merge-into-buffer", "sorted-union", "appears-in-order",
         "count-hidden-words"]),
    (2, ["unique-pair-sums", "three-sum-zero", "three-sum-closest", "count-triples-below", "count-triangles",
         "min-boats", "min-max-pair-sum", "max-pair-removals", "feed-the-kids"]),
    (3, ["widest-container", "merge-to-palindrome", "trapped-rain", "three-colors", "next-arrangement",
         "previous-arrangement", "next-bigger-number"]),
    (4, ["backspace-equal", "compare-versions", "interval-overlaps", "interval-union",
         "closest-pair-two-lists", "common-in-three", "cross-pairs-at-most"]),
    (5, ["longest-mountain", "shortest-unsorted-window", "trim-matching-ends", "two-squares"]),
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

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def S(n, alpha):
    return {"kind": "string", "n": n, "alphabet": alpha}

def Sr(nmin, nmax, alpha):
    return {"kind": "string", "nMin": nmin, "nMax": nmax, "alphabet": alpha}

def near_pal(n, alpha, flips=0, noise=""):
    s = {"kind": "nearPalindrome", "n": n, "alphabet": alpha, "flips": flips}
    if noise:
        s["noise"] = noise
    return s

def near_pal_r(nmin, nmax, alpha, flips=0, noise=""):
    s = {"kind": "nearPalindrome", "nMin": nmin, "nMax": nmax, "alphabet": alpha, "flips": flips}
    if noise:
        s["noise"] = noise
    return s

def words(n, minlen, maxlen, alpha):
    return {"kind": "wordArray", "n": n, "minLen": minlen, "maxLen": maxlen, "alphabet": alpha}

def words_r(nmin, nmax, minlen, maxlen, alpha):
    return {"kind": "wordArray", "nMin": nmin, "nMax": nmax, "minLen": minlen, "maxLen": maxlen,
            "alphabet": alpha}

def intervals(n, maxgap, maxlen):
    return {"kind": "disjointIntervals", "n": n, "maxGap": maxgap, "maxLen": maxlen}

def version(n, maxpart=9):
    """A dotted numeric version string: the sentence kind with '.' for its separator."""
    return {"kind": "sentence", "n": n, "minWord": 1, "maxWord": maxpart, "alphabet": "0123456789",
            "separator": "."}

def version_r(nmin, nmax, maxpart=9):
    return {"kind": "sentence", "nMin": nmin, "nMax": nmax, "minWord": 1, "maxWord": maxpart,
            "alphabet": "0123456789", "separator": "."}

VOWELS = "aeiouAEIOU"
MIXED = "aeiouAEIOUbcdfghjklmnpqrstvwxyz"

# ============================== Stage 0: opposite ends ==============================
prob(slug="reverse-vowels", stage=0, title="Reverse the Vowels", difficulty="Easy",
 whats="Reverse in Place, except each pointer first walks past every character it is not allowed to touch, so only the vowels trade places.",
 f=fn("reverseVowels", "String", ("String", "s")),
 statement="""
A crossword setter has a gimmick: take a word and turn only its vowels back to front, leaving every other letter exactly where it is. The vowels are `a`, `e`, `i`, `o` and `u`, in either case.

Return the word after that transformation.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of English letters and spaces"],
 hints=["If the word were nothing but vowels, which earlier rung would this be?",
        "A pointer has landed on a consonant. Should it take part in the swap, or do something else first?",
        "What stops the two pointers from swapping the same vowel twice?"],
 trigger="“Reverse only the characters that satisfy X” → a pointer at each end, each skipping the rest.",
 examples=[(["program"], "pragrom", "The o and the a trade places; every consonant stays put."),
           (["sky"], "sky", "There is no vowel to move."),
           (["Ice"], "ecI", "Capitals count as vowels too.")],
 tests=[["a"], ["b"], ["ab"], ["aeiou"], ["AEIOU"], ["hello world"]],
 gen=[{"seed": 6001, "count": 2, "args": [S(200000, MIXED)]},
      {"seed": 6002, "count": 1, "args": [S(200000, "bcdfg")]},
      {"seed": 6003, "count": 1, "args": [S(200000, VOWELS)]}],
 cross=[{"seed": 801, "count": 250, "args": [Sr(1, 10, "aebc")]},
        {"seed": 802, "count": 150, "args": [Sr(1, 6, "aeiXY")]}],
 ref="""
    public String reverseVowels(String s) {
        char[] out = s.toCharArray();
        int left = 0, right = out.length - 1;
        while (left < right) {
            while (left < right && !isVowel(out[left])) left++;     // walk past what must not move
            while (left < right && !isVowel(out[right])) right--;
            if (left < right) {
                char t = out[left];
                out[left++] = out[right];
                out[right--] = t;
            }
        }
        return new String(out);
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }""",
 brute="""
    public String reverseVowels(String s) {
        List<Character> found = new ArrayList<>();                  // pull the vowels out, reverse, put back
        for (int i = 0; i < s.length(); i++)
            if ("aeiouAEIOU".indexOf(s.charAt(i)) >= 0) found.add(s.charAt(i));
        Collections.reverse(found);
        char[] out = s.toCharArray();
        int at = 0;
        for (int i = 0; i < out.length; i++)
            if ("aeiouAEIOU".indexOf(out[i]) >= 0) out[i] = found.get(at++);
        return new String(out);
    }""")

prob(slug="first-mismatch", stage=0, title="Where the Mirror Breaks", difficulty="Easy",
 whats="The squeeze of Palindrome After Cleaning stopped at a yes or a no; this one reports WHERE the two sides first disagree, which is exactly the fact Palindrome After One Deletion has to act on.",
 f=fn("firstMismatch", "int", ("String", "s")),
 statement="""
A tester checks whether a code reads the same both ways, and when it does not, the report has to say where the symmetry first fails.

Walk one pointer in from each end. Return the index `i`, counted from the left, of the first pair where `s[i]` and `s[s.length - 1 - i]` differ. Return `-1` if the whole string reads the same in both directions.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["Which pairs of positions does a palindrome check actually compare?",
        "The earlier rung returned false at the first disagreement. What would you return instead?",
        "What is the answer when the two pointers meet without ever disagreeing?"],
 trigger="“Where does the mirror first break?” → the palindrome squeeze, returning the left index on the first clash.",
 examples=[(["abcba"], -1, "It reads the same in both directions."),
           (["abcca"], 1, "The b at index 1 faces a c, so that is where it first fails."),
           (["ab"], 0, "The very first pair disagrees.")],
 tests=[["a"], ["aa"], ["ab"], ["aba"], ["abab"], ["racecar"]],
 gen=[{"seed": 6011, "count": 2, "args": [near_pal(200000, "abcde", 0)]},
      {"seed": 6012, "count": 1, "args": [near_pal(200000, "ab", 1)]},
      {"seed": 6013, "count": 1, "args": [S(200000, "abcdefghij")]}],
 cross=[{"seed": 811, "count": 250, "args": [near_pal_r(1, 12, "ab", 1)]},
        {"seed": 812, "count": 150, "args": [Sr(1, 9, "abc")]}],
 ref="""
    public int firstMismatch(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) return left;
            left++;
            right--;
        }
        return -1;
    }""",
 brute="""
    public int firstMismatch(String s) {
        String backwards = new StringBuilder(s).reverse().toString();   // build the mirror, then compare
        for (int i = 0; i < s.length(); i++)
            if (s.charAt(i) != backwards.charAt(i)) return Math.min(i, s.length() - 1 - i);
        return -1;
    }""")

prob(slug="count-pairs-exact-sum", stage=0, title="Count Pairs With an Exact Total", difficulty="Medium",
 whats="Pair With a Given Sum, Sorted stopped at the first hit; counting them all means measuring the run of equal values at each end — and spotting when both pointers sit inside the SAME run.",
 f=fn("countPairsWithSum", "long", ("int[]", "sorted"), ("int", "target")),
 statement="""
A shop runs a “any two items for exactly `target`” offer. The price list is in increasing order and the same price may appear several times, once per item.

Count the index pairs `i < j` with `sorted[i] + sorted[j] == target`. `sorted` is already in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "-10^9 <= sorted[i] <= 10^9",
                  "-2 * 10^9 <= target <= 2 * 10^9", "sorted is in non-decreasing order"],
 hints=["The two ends add up to the target. How many pairs does that single discovery actually account for?",
        "Count how many copies of each of the two values sit at the two ends. What do you do with those two counts?",
        "What goes wrong with that multiplication when the value at the left end equals the value at the right end?"],
 trigger="“Count pairs with an exact sum in a sorted array” → squeeze, and on a hit multiply the two runs of equal values.",
 examples=[([[1, 1, 2, 2], 3], 4, "Each of the two 1s pairs with each of the two 2s."),
           ([[1, 1, 1], 2], 3, "All three values are equal, so any two of them make a pair."),
           ([[1, 2, 3], 7], 0, "")],
 tests=[[[1], 2], [[1, 1], 2], [[0, 0, 0, 0], 0], [[-5, 5], 0], [[1, 2, 3, 4], 5], [[2, 2, 2], 4]],
 # a target no two prices can reach: the nested loop never gets to stop early
 gen=[{"seed": 6021, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True), K(-5)]},
      {"seed": 6022, "count": 1, "args": [arr(200000, 1, 1000, sorted=True), K(1001)]},
      {"seed": 6023, "count": 1, "args": [arr(200000, 7, 7, sorted=True), K(14)]},
      {"seed": 6024, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True), K(0)]}],
 cross=[{"seed": 821, "count": 250, "args": [arrr(1, 10, -8, 8, sorted=True), I(-10, 10)]},
        {"seed": 822, "count": 150, "args": [arrr(1, 8, -3, 3, sorted=True), I(-4, 4)]}],
 ref="""
    public long countPairsWithSum(int[] sorted, int target) {
        long pairs = 0;
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            long sum = (long) sorted[left] + sorted[right];
            if (sum < target) left++;
            else if (sum > target) right--;
            else if (sorted[left] == sorted[right]) {
                long many = right - left + 1;                // one single run: any two of them pair up
                pairs += many * (many - 1) / 2;
                break;
            } else {
                int low = sorted[left], high = sorted[right];
                long lows = 0, highs = 0;
                while (left <= right && sorted[left] == low) {
                    left++;
                    lows++;
                }
                while (right >= left && sorted[right] == high) {
                    right--;
                    highs++;
                }
                pairs += lows * highs;                       // every copy of one against every copy of the other
            }
        }
        return pairs;
    }""",
 brute="""
    public long countPairsWithSum(int[] sorted, int target) {
        long pairs = 0;
        for (int i = 0; i < sorted.length; i++)
            for (int j = i + 1; j < sorted.length; j++)
                if ((long) sorted[i] + sorted[j] == target) pairs++;
        return pairs;
    }""")

prob(slug="closest-pair-sum", stage=0, title="Pair Closest to a Total", difficulty="Medium",
 whats="Count Pairs With an Exact Total settled only for exact hits; here every step also records the best near miss, which is the idea Triple Closest to a Target is built on.",
 f=fn("closestPairSum", "int[]", ("int[]", "sorted"), ("int", "target")),
 statement="""
A buyer wants two items from an increasing price list and will settle for the pair whose total comes nearest to `target`.

Return the two **values** `[a, b]` with `a <= b` of such a pair. If several pairs tie, prefer the one whose total is **closest** to `target`; if they are still tied, the one with the **smaller total**; and if they are still tied, the one with the **smaller `a`**. `sorted` is already in non-decreasing order and holds at least two entries.
""", constraints=["2 <= sorted.length <= 2 * 10^5", "-10^9 <= sorted[i] <= 10^9",
                  "-2 * 10^9 <= target <= 2 * 10^9", "sorted is in non-decreasing order"],
 hints=["Start with the cheapest and the dearest item. If their total overshoots, which pointer has to move, and why is that safe?",
        "You can no longer stop at the first exact hit. What do you have to carry along as the pointers move?",
        "Two different pairs can be equally close. Which of them does the question ask you to report?"],
 trigger="“Pair closest to a total in a sorted array” → the same squeeze, keeping the best near miss as you go.",
 examples=[([[1, 3, 4, 7], 8], [1, 7], "1 + 7 is exactly 8."),
           ([[1, 2, 8], 6], [1, 2], "The totals are 3, 9 and 10; 3 and 9 both miss by three, and the rule then prefers the smaller total."),
           ([[2, 4], 100], [2, 4], "There is only one pair to offer.")],
 tests=[[[1, 2], 0], [[1, 1], 2], [[0, 0], 5], [[-5, 5], 0], [[1, 2, 3, 4], 5],
        [[-1000000000, 1000000000], 0]],
 gen=[{"seed": 6031, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True), K(-5)]},
      {"seed": 6032, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True), I(-2000000, 2000000)]},
      {"seed": 6033, "count": 1, "args": [arr(200000, 1, 1000, sorted=True), K(1001)]},
      {"seed": 6034, "count": 1, "args": [arr(200000, 5, 5, sorted=True), K(0)]}],
 cross=[{"seed": 831, "count": 250, "args": [arrr(2, 10, -8, 8, sorted=True), I(-10, 10)]},
        {"seed": 832, "count": 150, "args": [arrr(2, 8, -3, 3, sorted=True), I(-4, 4)]}],
 ref="""
    public int[] closestPairSum(int[] sorted, int target) {
        int left = 0, right = sorted.length - 1;
        long bestGap = Long.MAX_VALUE, bestSum = 0;
        int bestA = 0, bestB = 0;
        while (left < right) {
            long sum = (long) sorted[left] + sorted[right];
            long gap = Math.abs(sum - target);
            // closest first, then the smaller total, then the smaller first value
            if (gap < bestGap || (gap == bestGap && (sum < bestSum
                    || (sum == bestSum && sorted[left] < bestA)))) {
                bestGap = gap;
                bestSum = sum;
                bestA = sorted[left];
                bestB = sorted[right];
            }
            if (sum == target) break;
            if (sum < target) left++;
            else right--;
        }
        return new int[]{bestA, bestB};
    }""",
 brute="""
    public int[] closestPairSum(int[] sorted, int target) {
        long bestGap = Long.MAX_VALUE, bestSum = 0;
        int bestA = 0, bestB = 0;
        for (int i = 0; i < sorted.length; i++)
            for (int j = i + 1; j < sorted.length; j++) {
                long sum = (long) sorted[i] + sorted[j];
                long gap = Math.abs(sum - target);
                if (gap < bestGap || (gap == bestGap && (sum < bestSum
                        || (sum == bestSum && sorted[i] < bestA)))) {
                    bestGap = gap;
                    bestSum = sum;
                    bestA = sorted[i];
                    bestB = sorted[j];
                }
            }
        return new int[]{bestA, bestB};
    }""")

prob(slug="count-pairs-in-range", stage=0, title="Pairs Inside a Range", difficulty="Medium",
 whats="Count Pairs Below a Total run twice: the input turns up unsorted, and “between lo and hi” is the count under hi minus the count under lo.",
 f=fn("countPairsInRange", "long", ("int[]", "nums"), ("long", "lo"), ("long", "hi")),
 statement="""
A courier charges by the combined weight of two parcels and only accepts a pair when that total lands inside an allowed band.

Count the index pairs `i < j` whose total `nums[i] + nums[j]` is at least `lo` and at most `hi`, both ends included. The weights arrive in no particular order.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "-4 * 10^9 <= lo <= hi <= 4 * 10^9"],
 hints=["The earlier rung needed the list in order. What is the very first thing to do here?",
        "Counting pairs below a limit is already solved. How do you turn “at most hi” and “at least lo” into two of those?",
        "If you count the pairs at most hi and the pairs at most lo − 1, what does the difference give you?"],
 trigger="“Count pairs inside a range” → sort, then the count-below squeeze at each end of the band and subtract.",
 examples=[([[1, 2, 3, 4], 5, 7], 4, "The totals 5, 5, 6 and 7 land in the band; 3 and 4 fall below it."),
           ([[1, 1], 2, 2], 1, ""),
           ([[5, 6], 0, 3], 0, "")],
 tests=[[[1], 0, 5], [[1, 1], 3, 4], [[0, 0, 0], 0, 0], [[-5, -5], -10, -10], [[1, 2, 3], -100, 100],
        [[-1000000000, 1000000000], 0, 0]],
 gen=[{"seed": 6041, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(-2000000000), K(2000000000)]},
      {"seed": 6042, "count": 1, "args": [arr(200000, 1, 1000000), K(500000), K(1500000)]},
      {"seed": 6043, "count": 1, "args": [arr(200000, 1, 1000000000), K(-10), K(-5)]},
      {"seed": 6044, "count": 1, "args": [arr(200000, 7, 7), K(14), K(14)]}],
 # lo and hi are pinned per spec, which is what keeps lo <= hi true for every input drawn
 cross=[{"seed": 841, "count": 60, "args": [arrr(1, 10, -8, 8), K(-10), K(10)]},
        {"seed": 842, "count": 60, "args": [arrr(1, 10, -8, 8), K(0), K(0)]},
        {"seed": 843, "count": 60, "args": [arrr(1, 10, -8, 8), K(-5), K(5)]},
        {"seed": 844, "count": 60, "args": [arrr(1, 8, -3, 3), K(2), K(8)]},
        {"seed": 845, "count": 60, "args": [arrr(1, 8, -3, 3), K(-20), K(-1)]},
        {"seed": 846, "count": 60, "args": [arrr(1, 8, 1, 4), K(1), K(100)]}],
 ref="""
    public long countPairsInRange(int[] nums, long lo, long hi) {
        Arrays.sort(nums);
        return atMost(nums, hi) - atMost(nums, lo - 1);
    }

    private long atMost(int[] sorted, long limit) {
        long pairs = 0;
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            if ((long) sorted[left] + sorted[right] <= limit) {
                pairs += right - left;                       // left fits with everything up to right
                left++;
            } else right--;
        }
        return pairs;
    }""",
 brute="""
    public long countPairsInRange(int[] nums, long lo, long hi) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) {
                long sum = (long) nums[i] + nums[j];
                if (sum >= lo && sum <= hi) pairs++;
            }
        return pairs;
    }""")

prob(slug="k-closest-values", stage=0, title="The k Closest Values", difficulty="Medium",
 whats="Squares of a Sorted List read a sorted array from both ends; here the two ends form a window you shrink, throwing away whichever end is further from x until only k values remain.",
 f=fn("kClosest", "int[]", ("int[]", "sorted"), ("int", "k"), ("int", "x")),
 statement="""
A shop wants to show the `k` prices nearest to what a customer asked for. The price list is in increasing order.

Return those `k` values in increasing order. When two values are the same distance from `x`, the **smaller** value counts as the closer one.
""", constraints=["1 <= k <= sorted.length <= 2 * 10^5", "-10^9 <= sorted[i] <= 10^9",
                  "-10^9 <= x <= 10^9", "sorted is in non-decreasing order"],
 hints=["Because the list is sorted, what shape must the answer have inside it?",
        "Start with the whole list as your window. Which single value is the easiest one to rule out?",
        "The two ends are the same distance from x. Which one goes, given the tie rule?"],
 trigger="“The k closest values in a sorted array” → start with everything and drop the worse end until k are left.",
 examples=[([[1, 2, 3, 4, 5], 3, 3], [2, 3, 4], "3 is spot on, and 2 and 4 are one away each."),
           ([[1, 2, 3, 4, 5], 2, 6], [4, 5], "6 sits past the end, so the answer is the top of the list."),
           ([[1, 5], 1, 3], [1], "Both are two away, and the smaller value wins the tie.")],
 tests=[[[1], 1, 1], [[1, 2], 1, 1], [[1, 2], 2, 5], [[0, 0, 0], 2, 0], [[-5, -2, 0, 3], 2, -1],
        [[1000000000, 1000000000], 1, -1000000000]],
 gen=[{"seed": 6051, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True), K(100000), K(0)]},
      {"seed": 6052, "count": 1, "args": [arr(200000, 1, 1000000, sorted=True), K(1), K(500000)]},
      {"seed": 6053, "count": 1, "args": [arr(200000, 1, 1000000, sorted=True), K(200000), K(-1000000000)]},
      {"seed": 6054, "count": 1, "args": [arr(200000, 5, 5, sorted=True), K(3), K(5)]}],
 # fixed lengths, so every k drawn really satisfies k <= sorted.length
 cross=[{"seed": 851, "count": 250, "args": [arr(8, -10, 10, sorted=True), I(1, 8), I(-12, 12)]},
        {"seed": 852, "count": 150, "args": [arr(4, -4, 4, sorted=True), I(1, 4), I(-5, 5)]},
        {"seed": 853, "count": 60, "args": [arr(1, -3, 3, sorted=True), K(1), I(-4, 4)]}],
 ref="""
    public int[] kClosest(int[] sorted, int k, int x) {
        int left = 0, right = sorted.length - 1;
        while (right - left + 1 > k) {
            // on a tie the larger value is the further one, so it is the one that goes
            if ((long) x - sorted[left] > (long) sorted[right] - x) left++;
            else right--;
        }
        return Arrays.copyOfRange(sorted, left, right + 1);
    }""",
 brute="""
    public int[] kClosest(int[] sorted, int k, int x) {
        Integer[] order = new Integer[sorted.length];                // sort everything by distance and take k
        for (int i = 0; i < sorted.length; i++) order[i] = sorted[i];
        Arrays.sort(order, (p, q) -> {
            long byGap = Math.abs((long) p - x) - Math.abs((long) q - x);
            if (byGap != 0) return byGap < 0 ? -1 : 1;
            return Integer.compare(p, q);
        });
        int[] out = new int[k];
        for (int i = 0; i < k; i++) out[i] = order[i];
        Arrays.sort(out);
        return out;
    }""")

# ============================== Stage 1: reader & writer ==============================
prob(slug="remove-range", stage=1, title="Remove a Range of Values", difficulty="Easy",
 whats="Remove a Value with a wider keep-rule: the writer advances when an entry falls OUTSIDE [lo, hi], instead of when it differs from one number.",
 f=fn("removeInRange", "int[]", ("int[]", "nums"), ("int", "lo"), ("int", "hi")),
 statement="""
A lab discards every reading that falls inside a faulty band of its instrument, and keeps the rest in the order they were taken.

Return the kept readings: every entry of `nums` that is **less than `lo` or greater than `hi`**, in the original order. Do the compacting inside `nums` with a writer index rather than building a second list.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "-10^9 <= lo <= hi <= 10^9"],
 hints=["Which earlier rung is this, if the band held exactly one value?",
        "Only one line of that rung has to change. Which line, and into what?",
        "Does the writer ever overtake the reader?"],
 trigger="“Filter in place on a condition, order preserved” → a reader index and a writer index moving together.",
 examples=[([[1, 5, 3, 9], 2, 6], [1, 9], "5 and 3 are inside the band; 1 and 9 are not."),
           ([[4, 4], 4, 4], [], "Everything is inside the band, so nothing is left."),
           ([[7], 1, 2], [7], "")],
 tests=[[[1], 1, 1], [[0, 0, 0], 0, 0], [[1, 2, 3], 2, 2], [[-5, 0, 5], -1, 1], [[1, 2, 3], 9, 9],
        [[-1000000000, 1000000000], -1000000000, 1000000000]],
 gen=[{"seed": 6061, "count": 2, "args": [arr(200000, 1, 10), K(3), K(7)]},
      {"seed": 6062, "count": 1, "args": [arr(200000, 1, 1), K(1), K(1)]},
      {"seed": 6063, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(-10), K(10)]}],
 cross=[{"seed": 861, "count": 70, "args": [arrr(1, 10, 1, 8), K(3), K(5)]},
        {"seed": 862, "count": 70, "args": [arrr(1, 10, -5, 5), K(0), K(0)]},
        {"seed": 863, "count": 70, "args": [arrr(1, 8, -4, 4), K(-2), K(2)]},
        {"seed": 864, "count": 70, "args": [arrr(1, 8, 1, 4), K(9), K(9)]}],
 ref="""
    public int[] removeInRange(int[] nums, int lo, int hi) {
        int write = 0;
        for (int read = 0; read < nums.length; read++)
            if (nums[read] < lo || nums[read] > hi) nums[write++] = nums[read];
        return Arrays.copyOf(nums, write);
    }""",
 brute="""
    public int[] removeInRange(int[] nums, int lo, int hi) {
        int n = nums.length, i = 0;
        while (i < n) {
            if (nums[i] >= lo && nums[i] <= hi) {
                for (int j = i; j < n - 1; j++) nums[j] = nums[j + 1];   // delete it and close the gap
                n--;
            } else i++;
        }
        return Arrays.copyOf(nums, n);
    }""")

prob(slug="dedupe-at-most-k", stage=1, title="Keep at Most k of Each", difficulty="Medium",
 whats="Keep at Most Two of Each with the look-back distance turned into a parameter: compare with the value k slots back in the kept part instead of exactly two.",
 f=fn("dedupeAtMostK", "int[]", ("int[]", "sorted"), ("int", "k")),
 statement="""
A competition allows each entrant to submit a number at most `k` times. The sorted list of submissions has to be trimmed so that no number appears more than `k` times, keeping the order.

Return the trimmed entries of `sorted`. `sorted` is already in non-decreasing order.
""", constraints=["1 <= sorted.length <= 2 * 10^5", "1 <= k <= sorted.length",
                  "-10^9 <= sorted[i] <= 10^9", "sorted is in non-decreasing order"],
 hints=["The earlier rung looked two slots back in the part it had already kept. Why two?",
        "If you want to keep at most k copies, how far back should the comparison reach?",
        "What has to happen while the kept part is still shorter than k?"],
 trigger="“Keep at most k copies of each value in sorted data” → writer index, compared with the value k slots back.",
 examples=[([[1, 1, 1, 2], 2], [1, 1, 2], "Only two of the three 1s survive."),
           ([[5, 5, 5], 1], [5], ""),
           ([[1, 2, 3], 3], [1, 2, 3], "Nothing appears more than three times already.")],
 tests=[[[1], 1], [[1, 1], 1], [[1, 1], 2], [[2, 2, 2, 2], 3], [[-1, -1, 0, 0, 0], 2], [[7, 7, 7], 1]],
 # fixed lengths, so every k drawn really satisfies k <= sorted.length
 gen=[{"seed": 6071, "count": 2, "args": [arr(200000, 1, 100, sorted=True), K(3)]},
      {"seed": 6072, "count": 1, "args": [arr(200000, 1, 1, sorted=True), K(1)]},
      {"seed": 6073, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True), K(2)]}],
 cross=[{"seed": 871, "count": 250, "args": [arr(10, 1, 4, sorted=True), I(1, 10)]},
        {"seed": 872, "count": 150, "args": [arr(6, -2, 2, sorted=True), I(1, 6)]}],
 ref="""
    public int[] dedupeAtMostK(int[] sorted, int k) {
        int write = 0;
        for (int read = 0; read < sorted.length; read++)
            // the kept part is sorted too, so the value k back is the kth copy of this value
            if (write < k || sorted[read] != sorted[write - k]) sorted[write++] = sorted[read];
        return Arrays.copyOf(sorted, write);
    }""",
 brute="""
    public int[] dedupeAtMostK(int[] sorted, int k) {
        List<Integer> kept = new ArrayList<>();
        int i = 0;
        while (i < sorted.length) {                                 // count each run, then keep min(run, k)
            int j = i;
            while (j < sorted.length && sorted[j] == sorted[i]) j++;
            for (int t = 0; t < Math.min(j - i, k); t++) kept.add(sorted[i]);
            i = j;
        }
        int[] out = new int[kept.size()];
        for (int t = 0; t < out.length; t++) out[t] = kept.get(t);
        return out;
    }""")

prob(slug="squash-spaces", stage=1, title="Squash the Spaces", difficulty="Easy",
 whats="Zeros to the End used a writer that only advances on a keeper; here the keep-rule looks at what the writer put down LAST, so a whole run of spaces collapses into one.",
 f=fn("squashSpaces", "String", ("String", "s")),
 statement="""
A label printer tidies up what people type: runs of spaces become a single space, and any spaces at the very start or the very end disappear altogether.

Return the tidied text.
""", constraints=["1 <= s.length <= 2 * 10^5",
                  "s consists of lowercase English letters and spaces"],
 hints=["Walk the text once with a writer index. When should a letter be written?",
        "You are looking at a space. What do you need to know about what you wrote last to decide?",
        "Which spaces does that rule still let through that the question does not want?"],
 trigger="“Collapse runs / trim in one pass” → a writer index whose rule looks at the last character written.",
 examples=[(["  a  b  "], "a b", "The runs collapse and the outer spaces go."),
           (["abc"], "abc", ""),
           (["   "], "", "Nothing but spaces, so nothing is left.")],
 tests=[[" "], ["a"], ["a "], [" a"], ["a  b"], ["  ab  cd  "]],
 gen=[{"seed": 6081, "count": 2, "args": [S(200000, "ab   ")]},
      {"seed": 6082, "count": 1, "args": [S(200000, " ")]},
      {"seed": 6083, "count": 1, "args": [S(200000, "abcdefghij ")]}],
 cross=[{"seed": 881, "count": 250, "args": [Sr(1, 12, "ab  ")]},
        {"seed": 882, "count": 150, "args": [Sr(1, 6, "a ")]}],
 ref="""
    public String squashSpaces(String s) {
        char[] out = new char[s.length()];
        int write = 0;
        for (int read = 0; read < s.length(); read++) {
            char c = s.charAt(read);
            if (c != ' ') out[write++] = c;
            // a space only earns its place after a letter, which rules out the leading run too
            else if (write > 0 && out[write - 1] != ' ') out[write++] = ' ';
        }
        while (write > 0 && out[write - 1] == ' ') write--;      // and that leaves at most one at the end
        return new String(out, 0, write);
    }""",
 brute="""
    public String squashSpaces(String s) {
        StringBuilder sb = new StringBuilder();                  // split the text up and put it back together
        for (String part : s.split(" ")) {
            if (part.isEmpty()) continue;
            if (sb.length() > 0) sb.append(' ');
            sb.append(part);
        }
        return sb.toString();
    }""")

prob(slug="sorted-union", stage=1, title="Union of Two Sorted Lists", difficulty="Easy",
 whats="Merge Into the Free Space walked two sorted lists at once; add Dedupe a Sorted List's “compare with what you wrote last” and that merge becomes a union.",
 f=fn("sortedUnion", "int[]", ("int[]", "a"), ("int[]", "b")),
 statement="""
Two libraries each send a sorted catalogue of the reference numbers they hold, repeats and all. The union catalogue should list every number either library holds, once each.

Return those numbers in increasing order. Both `a` and `b` are already in non-decreasing order.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "-10^9 <= a[i], b[i] <= 10^9", "a and b are in non-decreasing order"],
 hints=["Both lists are in order. Which of the two front entries belongs in the answer first?",
        "Which earlier rung already walks two sorted lists in step?",
        "A number can turn up in both lists, and twice in one of them. What single check keeps it from being written twice?"],
 trigger="“Union of sorted lists” → merge the two, writing a value only when it differs from the last one written.",
 examples=[([[1, 2, 2], [2, 3]], [1, 2, 3], "The 2 appears three times across the two lists and once in the answer."),
           ([[1], [1]], [1], ""),
           ([[1, 3], [2, 4]], [1, 2, 3, 4], "")],
 tests=[[[1], [2]], [[1, 1], [1, 1]], [[0], [0]], [[-5, -5, 0], [0, 5]], [[1, 2, 3], [4, 5, 6]],
        [[-1000000000], [1000000000]]],
 gen=[{"seed": 6091, "count": 2, "args": [arr(200000, 1, 1000, sorted=True), arr(200000, 1, 1000, sorted=True)]},
      {"seed": 6092, "count": 1, "args": [arr(200000, 1, 1, sorted=True), arr(200000, 1, 1, sorted=True)]},
      {"seed": 6093, "count": 1, "args": [arr(200000, -1000000000, 0, sorted=True),
                                          arr(200000, 1, 1000000000, sorted=True)]}],
 cross=[{"seed": 891, "count": 250, "args": [arrr(1, 10, 1, 6, sorted=True), arrr(1, 10, 1, 6, sorted=True)]},
        {"seed": 892, "count": 150, "args": [arrr(1, 8, -3, 3, sorted=True), arrr(1, 8, -3, 3, sorted=True)]}],
 ref="""
    public int[] sortedUnion(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, write = 0;
        while (i < a.length || j < b.length) {
            int next;
            if (j == b.length || (i < a.length && a[i] <= b[j])) next = a[i++];
            else next = b[j++];
            if (write == 0 || out[write - 1] != next) out[write++] = next;   // skip what was just written
        }
        return Arrays.copyOf(out, write);
    }""",
 brute="""
    public int[] sortedUnion(int[] a, int[] b) {
        TreeSet<Integer> all = new TreeSet<>();                  // throw everything into a sorted set
        for (int x : a) all.add(x);
        for (int x : b) all.add(x);
        int[] out = new int[all.size()];
        int at = 0;
        for (int x : all) out[at++] = x;
        return out;
    }""")

prob(slug="count-hidden-words", stage=1, title="How Many Words Are Hidden", difficulty="Medium",
 whats="Does the Word Appear in Order? answered one word with one walk of the text; doing that per word would mean a walk each, so instead every word queues on the letter it is waiting for and a single walk serves them all.",
 f=fn("countHiddenWords", "int", ("String", "s"), ("String[]", "words")),
 statement="""
A puzzle hides words inside a long line of letters: a word counts as hidden when its letters appear in the line in order, though not necessarily next to each other.

Return how many of the given `words` are hidden in `s`. A word that appears twice in the list counts twice.
""", constraints=["1 <= s.length <= 10^5", "1 <= words.length <= 10^4",
                  "1 <= words[i].length <= 50",
                  "s and words[i] consist of lowercase English letters"],
 hints=["Checking one word is the earlier rung. What does checking all of them cost if you do each separately?",
        "At any moment a word is waiting for one particular letter. How many different letters can be waited for?",
        "So when you read a letter of s, which words should move forward — and where do they wait next?"],
 trigger="“How many of these are subsequences?” → park each word on the letter it needs, then walk the text once.",
 examples=[(["abcde", ["ace", "aec", "abcde"]], 2, "ace and abcde are hidden in order; aec is not."),
           (["aaa", ["a", "aa", "aaaa"]], 2, "There are only three a's to go round."),
           (["xyz", ["q"]], 0, "")],
 tests=[["a", ["a"]], ["a", ["b"]], ["ab", ["ba"]], ["abc", ["abc", "abc"]], ["aaaa", ["aa", "aaa"]],
        ["abcabc", ["cba", "aabbcc", "abcabc"]]],
 # the line is all a's while the words are peppered with b's, so a naive check scans the whole
 # line for each word before giving up
 gen=[{"seed": 6101, "count": 1, "args": [S(100000, "a"), words(10000, 50, 50, "ab")]},
      {"seed": 6102, "count": 1, "args": [S(100000, "a"), words(10000, 20, 50, "ab")]},
      {"seed": 6103, "count": 1, "args": [S(100000, "ab"), words(10000, 30, 50, "abc")]},
      {"seed": 6104, "count": 1, "args": [S(100000, "abcde"), words(10000, 10, 20, "abcde")]}],
 cross=[{"seed": 901, "count": 250, "args": [Sr(1, 12, "abc"), words_r(1, 8, 1, 4, "abc")]},
        {"seed": 902, "count": 150, "args": [Sr(1, 8, "ab"), words_r(1, 6, 1, 3, "ab")]}],
 ref="""
    public int countHiddenWords(String s, String[] words) {
        List<List<int[]>> waiting = new ArrayList<>();           // one queue per letter being waited for
        for (int c = 0; c < 26; c++) waiting.add(new ArrayList<>());
        for (int w = 0; w < words.length; w++)
            waiting.get(words[w].charAt(0) - 'a').add(new int[]{w, 0});
        int hidden = 0;
        for (int i = 0; i < s.length(); i++) {
            List<int[]> ready = waiting.get(s.charAt(i) - 'a');
            if (ready.isEmpty()) continue;
            List<int[]> moving = new ArrayList<>(ready);         // this queue empties and refills below
            ready.clear();
            for (int[] at : moving) {
                int w = at[0], next = at[1] + 1;
                if (next == words[w].length()) hidden++;         // that word has run out of letters to need
                else waiting.get(words[w].charAt(next) - 'a').add(new int[]{w, next});
            }
        }
        return hidden;
    }""",
 brute="""
    public int countHiddenWords(String s, String[] words) {
        int hidden = 0;
        for (String w : words) {                                 // one full walk of the line per word
            int at = 0;
            for (int i = 0; i < s.length() && at < w.length(); i++)
                if (s.charAt(i) == w.charAt(at)) at++;
            if (at == w.length()) hidden++;
        }
        return hidden;
    }""")

# ============================== Stage 2: sort first, then pointers ==============================
prob(slug="unique-pair-sums", stage=2, title="Distinct Pairs With a Total", difficulty="Medium",
 whats="Pair With a Given Sum, Sorted turned into a listing job: sort, squeeze, and step past equal values on both sides so each pair of VALUES is reported once — the skipping Triples That Cancel Out needs at two levels at once.",
 f=fn("uniquePairs", "List<List<Integer>>", ("int[]", "nums"), ("int", "target")),
 statement="""
A quiz asks which two card values add up to a given total. Cards may be repeated in the pack, but an answer is about **values**, so the same pair of values must not be listed twice.

Return every distinct pair `[a, b]` with `a <= b` and `a + b == target`, sorted by `a` increasing. The input arrives in no particular order.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "-2 * 10^9 <= target <= 2 * 10^9"],
 hints=["The list is unsorted and the answer has to come out in order. What does that suggest doing first?",
        "Once sorted, which earlier rung finds one such pair?",
        "You have just recorded a pair. What must the pointers do before they look for the next one?"],
 trigger="“List the distinct pairs with a given sum” → sort, squeeze, and skip runs of equal values after each hit.",
 examples=[([[1, 2, 3, 4, 3], 5], [[1, 4], [2, 3]], "The pair 2 and 3 is listed once, although there are two 3s."),
           ([[1, 1, 1], 2], [[1, 1]], ""),
           ([[1, 2], 9], [], "")],
 tests=[[[1], 2], [[1, 1], 2], [[0, 0, 0], 0], [[-1, 1, -1, 1], 0], [[2, 2, 3, 3], 5], [[5], 10]],
 gen=[{"seed": 6111, "count": 1, "args": [arr(200000, 1, 1000000000), K(-5)]},
      {"seed": 6112, "count": 1, "args": [arr(200000, 1, 1000), K(1001)]},
      {"seed": 6113, "count": 1, "args": [arr(200000, 7, 7), K(14)]},
      {"seed": 6114, "count": 1, "args": [arr(200000, -1000, 1000), K(0)]}],
 cross=[{"seed": 911, "count": 250, "args": [arrr(1, 10, -8, 8), I(-10, 10)]},
        {"seed": 912, "count": 150, "args": [arrr(1, 8, -3, 3), I(-4, 4)]}],
 ref="""
    public List<List<Integer>> uniquePairs(int[] nums, int target) {
        Arrays.sort(nums);
        List<List<Integer>> out = new ArrayList<>();
        int left = 0, right = nums.length - 1;
        while (left < right) {
            long sum = (long) nums[left] + nums[right];
            if (sum < target) left++;
            else if (sum > target) right--;
            else {
                out.add(List.of(nums[left], nums[right]));
                int low = nums[left], high = nums[right];
                while (left < right && nums[left] == low) left++;      // past every copy of this value
                while (left < right && nums[right] == high) right--;
            }
        }
        return out;
    }""",
 brute="""
    public List<List<Integer>> uniquePairs(int[] nums, int target) {
        Set<List<Integer>> seen = new TreeSet<>((p, q) -> {
            int byFirst = Integer.compare(p.get(0), q.get(0));
            return byFirst != 0 ? byFirst : Integer.compare(p.get(1), q.get(1));
        });
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if ((long) nums[i] + nums[j] == target)
                    seen.add(List.of(Math.min(nums[i], nums[j]), Math.max(nums[i], nums[j])));
        return new ArrayList<>(seen);
    }""")

prob(slug="count-triples-below", stage=2, title="Triples Under a Total", difficulty="Medium",
 whats="Count Pairs Below a Total with one more number fixed in front, exactly the way Triples That Cancel Out does it: sort, fix the first, then squeeze what is left.",
 f=fn("countTriplesBelow", "long", ("int[]", "nums"), ("long", "target")),
 statement="""
A haulier can take three parcels in one run as long as their combined weight comes in under a limit.

Count the index triples `i < j < k` whose total `nums[i] + nums[j] + nums[k]` is **strictly less than** `target`. The weights arrive in no particular order.
""", constraints=["3 <= nums.length <= 3000", "-10^5 <= nums[i] <= 10^5",
                  "-10^9 <= target <= 10^9"],
 hints=["Three nested loops is the obvious plan. What does sorting first let you replace?",
        "Fix the smallest of the three. What question is left about the rest of the list?",
        "When a triple fits, how many other triples does that one discovery settle?"],
 trigger="“Count triples under a limit” → sort, fix one, then the count-pairs-below squeeze on the rest.",
 examples=[([[1, 2, 3, 4], 8], 2, "1 + 2 + 3 and 1 + 2 + 4 come in under 8; the other two triples do not."),
           ([[0, 0, 0], 1], 1, ""),
           ([[5, 6, 7], 1], 0, "")],
 tests=[[[1, 2, 3], 100], [[0, 0, 0], 0], [[-1, -1, -1], -2], [[1, 1, 1], 4],
        [[-100000, -100000, -100000], 0], [[1, 2, 3, 4, 5], 10]],
 gen=[{"seed": 6121, "count": 1, "args": [arr(3000, -100000, 100000), K(1000000000)]},
      {"seed": 6122, "count": 1, "args": [arr(3000, -100000, 100000), K(0)]},
      {"seed": 6123, "count": 1, "args": [arr(3000, 1, 100000), K(150000)]},
      {"seed": 6124, "count": 1, "args": [arr(3000, 7, 7), K(22)]}],
 cross=[{"seed": 921, "count": 250, "args": [arrr(3, 10, -8, 8), I(-20, 20)]},
        {"seed": 922, "count": 150, "args": [arrr(3, 8, -3, 3), I(-8, 8)]}],
 ref="""
    public long countTriplesBelow(int[] nums, long target) {
        Arrays.sort(nums);
        long triples = 0;
        for (int i = 0; i < nums.length - 2; i++) {
            int left = i + 1, right = nums.length - 1;
            while (left < right) {
                if ((long) nums[i] + nums[left] + nums[right] < target) {
                    triples += right - left;                     // left fits with everything up to right
                    left++;
                } else right--;
            }
        }
        return triples;
    }""",
 brute="""
    public long countTriplesBelow(int[] nums, long target) {
        long triples = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                for (int k = j + 1; k < nums.length; k++)
                    if ((long) nums[i] + nums[j] + nums[k] < target) triples++;
        return triples;
    }""")

prob(slug="min-max-pair-sum", stage=2, title="Fairest Pairing", difficulty="Medium",
 whats="Fewest Boats' greedy pairing of the two ends, measured rather than counted: the lightest goes with the heaviest, and the worst of those totals is the answer.",
 f=fn("minMaxPairSum", "int", ("int[]", "nums")),
 statement="""
A rowing club pairs up its members for the doubles, and every member must be in exactly one pair. A pair's load is the sum of the two members' weights, and the club wants the **heaviest** pair to be as light as possible.

Return that smallest possible heaviest load. The number of members is even.
""", constraints=["2 <= nums.length <= 2 * 10^5", "nums.length is even", "1 <= nums[i] <= 10^9"],
 hints=["Think about the heaviest member. Who should they be paired with, and why could nothing else be better?",
        "Once the heaviest is settled, what does the rest of the problem look like?",
        "If you sort the weights, which pairs does that rule actually produce?"],
 trigger="“Pair everything up, minimise the worst pair” → sort, then pair the two ends inwards.",
 examples=[([[1, 4, 3, 2]], 5, "Pair 1 with 4 and 2 with 3; both load to 5."),
           ([[1, 1]], 2, ""),
           ([[1, 2, 3, 4, 5, 6]], 7, "Every pair loads to 7.")],
 tests=[[[1, 1]], [[1, 2]], [[1, 1, 1, 1]], [[1, 2, 3, 4]], [[1000000000, 1000000000]],
        [[5, 1, 4, 2, 3, 6]]],
 gen=[{"seed": 6131, "count": 1, "args": [arr(200000, 1, 1000000000)]},
      {"seed": 6132, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 6133, "count": 1, "args": [arr(199998, 1, 1000)]},
      {"seed": 6134, "count": 1, "args": [arr(200000, 1, 2)]}],
 # the brute tries every pairing, so crosscheck inputs stay tiny - and even, as the statement promises
 cross=[{"seed": 931, "count": 120, "args": [arr(8, 1, 12)]},
        {"seed": 932, "count": 80, "args": [arr(6, 1, 9)]},
        {"seed": 933, "count": 60, "args": [arr(4, 1, 6)]},
        {"seed": 934, "count": 60, "args": [arr(2, 1, 4)]}],
 ref="""
    public int minMaxPairSum(int[] nums) {
        Arrays.sort(nums);
        int worst = 0;
        for (int left = 0, right = nums.length - 1; left < right; left++, right--)
            worst = Math.max(worst, nums[left] + nums[right]);
        return worst;
    }""",
 brute="""
    public int minMaxPairSum(int[] nums) {
        boolean[] taken = new boolean[nums.length];
        return best(nums, taken, 0);
    }

    // try every way of pairing the members up and keep the kindest worst pair
    private int best(int[] nums, boolean[] taken, int paired) {
        int first = -1;
        for (int i = 0; i < nums.length; i++)
            if (!taken[i]) { first = i; break; }
        if (first < 0) return 0;
        taken[first] = true;
        int answer = Integer.MAX_VALUE;
        for (int j = first + 1; j < nums.length; j++) {
            if (taken[j]) continue;
            taken[j] = true;
            answer = Math.min(answer, Math.max(nums[first] + nums[j], best(nums, taken, paired + 1)));
            taken[j] = false;
        }
        taken[first] = false;
        return answer;
    }""")

prob(slug="feed-the-kids", stage=2, title="Feeding the Children", difficulty="Easy",
 whats="Fewest Boats' sorted walk over two ends becomes a sorted walk over two LISTS: the smallest appetite takes the smallest portion that still covers it.",
 f=fn("maxFed", "int", ("int[]", "appetite"), ("int[]", "portions")),
 statement="""
A canteen has a tray of portions and a queue of children. A child is satisfied by any portion at least as large as their appetite, and each portion can go to at most one child.

Return the largest number of children that can be satisfied. Both lists arrive in no particular order.
""", constraints=["1 <= appetite.length <= 2 * 10^5", "1 <= portions.length <= 2 * 10^5",
                  "1 <= appetite[i] <= 10^9", "1 <= portions[j] <= 10^9"],
 hints=["Take the child with the smallest appetite. Which portion would you rather give them — the smallest that works, or a bigger one?",
        "What does that choice cost you later, compared with any other choice?",
        "If both lists were in order, how would you walk them?"],
 trigger="“Match two lists under a ≥ rule, as many as possible” → sort both and walk them together.",
 examples=[([[1, 2, 3], [1, 1]], 1, "Only one portion is big enough for even the least hungry child."),
           ([[1, 2], [1, 2, 3]], 2, "Both children can be fed."),
           ([[5], [1, 2]], 0, "")],
 tests=[[[1], [1]], [[2], [1]], [[1, 1], [1]], [[1, 2, 3], [3, 3, 3]], [[1000000000], [1000000000]],
        [[3, 1, 2], [1, 1, 3]]],
 gen=[{"seed": 6141, "count": 1, "args": [arr(200000, 1, 1000000000), arr(200000, 1, 1000000000)]},
      {"seed": 6142, "count": 1, "args": [arr(200000, 500000000, 1000000000), arr(200000, 1, 499999999)]},
      {"seed": 6143, "count": 1, "args": [arr(200000, 1, 100), arr(200000, 1, 100)]},
      {"seed": 6144, "count": 1, "args": [arr(200000, 7, 7), arr(200000, 7, 7)]}],
 cross=[{"seed": 941, "count": 250, "args": [arrr(1, 10, 1, 8), arrr(1, 10, 1, 8)]},
        {"seed": 942, "count": 150, "args": [arrr(1, 8, 1, 4), arrr(1, 8, 1, 4)]}],
 ref="""
    public int maxFed(int[] appetite, int[] portions) {
        Arrays.sort(appetite);
        Arrays.sort(portions);
        int child = 0;
        for (int portion = 0; portion < portions.length && child < appetite.length; portion++)
            if (portions[portion] >= appetite[child]) child++;   // this portion settles the hungriest left
        return child;
    }""",
 brute="""
    public int maxFed(int[] appetite, int[] portions) {
        Arrays.sort(appetite);
        boolean[] used = new boolean[portions.length];
        int fed = 0;
        for (int want : appetite) {                              // rescan the whole tray for every child
            int pick = -1;
            for (int j = 0; j < portions.length; j++)
                if (!used[j] && portions[j] >= want && (pick < 0 || portions[j] < portions[pick])) pick = j;
            if (pick >= 0) {
                used[pick] = true;
                fed++;
            }
        }
        return fed;
    }""")

# ============================== Stage 3: moving by a greedy rule ==============================
prob(slug="merge-to-palindrome", stage=3, title="Merge Until It Mirrors", difficulty="Medium",
 whats="Palindrome After Cleaning squeezed two pointers inwards comparing what it found; here a mismatch is not fatal — the smaller side swallows its neighbour and the squeeze carries on, which is the greedy move this stage is about.",
 f=fn("minMerges", "int", ("int[]", "nums")),
 statement="""
A row of weights sits on a bench. In one operation you may take two **neighbouring** weights and fuse them into a single weight equal to their total.

Return the fewest operations needed before the row reads the same in both directions.
""", constraints=["1 <= nums.length <= 3000", "1 <= nums[i] <= 10^9",
                  "totals can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["Compare the two ends. If they already match, what is left to worry about?",
        "They do not match, so one of them has to grow. Which one, and why is there no choice?",
        "Why can fusing on the smaller side never turn out to be the wrong move?"],
 trigger="“Fuse neighbours until it mirrors” → squeeze from both ends, growing whichever side is behind.",
 examples=[([[1, 2, 3, 1]], 1, "Fusing the 2 and the 3 leaves 1, 5, 1."),
           ([[1, 2, 1]], 0, "It already reads the same both ways."),
           ([[1, 2]], 1, "Fusing them leaves one weight, which mirrors trivially.")],
 tests=[[[1]], [[1, 1]], [[1, 2]], [[2, 1, 2]], [[1, 1, 1, 1]], [[1, 2, 3, 4, 5]]],
 gen=[{"seed": 6151, "count": 1, "args": [arr(3000, 1, 1000000000)]},
      {"seed": 6152, "count": 1, "args": [arr(3000, 1, 3)]},
      {"seed": 6153, "count": 1, "args": [arr(3000, 1, 1)]},
      {"seed": 6154, "count": 1, "args": [arr(2999, 1, 100)]}],
 cross=[{"seed": 951, "count": 250, "args": [arrr(1, 9, 1, 4)]},
        {"seed": 952, "count": 150, "args": [arrr(1, 7, 1, 2)]}],
 ref="""
    public int minMerges(int[] nums) {
        int left = 0, right = nums.length - 1, merges = 0;
        long low = nums[left], high = nums[right];
        while (left < right) {
            if (low == high) {
                left++;
                right--;
                if (left < right) {
                    low = nums[left];
                    high = nums[right];
                }
            } else if (low < high) {
                low += nums[++left];                             // the lighter side swallows its neighbour
                merges++;
            } else {
                high += nums[--right];
                merges++;
            }
        }
        return merges;
    }""",
 brute="""
    public int minMerges(int[] nums) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        // blocks[i][j] = the most blocks nums[i..j] can be cut into so the block totals read as a palindrome
        int[][] blocks = new int[n][n];
        for (int len = 1; len <= n; len++)
            for (int i = 0; i + len - 1 < n; i++) {
                int j = i + len - 1;
                if (i == j) {
                    blocks[i][j] = 1;
                    continue;
                }
                int best = 1;                                    // fusing the whole stretch always works
                for (int a = i; a < j; a++) {
                    long head = prefix[a + 1] - prefix[i];
                    for (int b = j; b > a; b--) {
                        long tail = prefix[j + 1] - prefix[b];
                        if (tail > head) break;
                        if (tail == head)
                            best = Math.max(best, 2 + (a + 1 <= b - 1 ? blocks[a + 1][b - 1] : 0));
                    }
                }
                blocks[i][j] = best;
            }
        return n - blocks[0][n - 1];
    }""")

prob(slug="previous-arrangement", stage=3, title="Previous Arrangement", difficulty="Medium",
 whats="Next Arrangement with every comparison turned round: find the last place that can be made SMALLER, swap in the largest value still below it, and then make the tail as large as possible.",
 f=fn("prevPermutation", "void", ("int[]", "nums"), out=0),
 statement="""
A combination lock shows a row of numbers, and the dial can be set to any rearrangement of exactly those numbers. Arrangements are ordered as if each were read off left to right and compared entry by entry.

Change `nums` **in place** into the arrangement immediately **before** it in that order. If it is already the very first arrangement, change it into the very last one. Your method returns nothing; the row itself is the answer. Numbers may repeat.
""", constraints=["1 <= nums.length <= 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Next Arrangement looked for the last position that could be made bigger. What is the matching question here?",
        "Once you have found that position, which of the values to its right should move into it?",
        "After the swap, should the tail end up as small as possible or as large as possible?"],
 trigger="“The previous arrangement in order” → Next Arrangement with every comparison reversed.",
 examples=[([[1, 3, 2]], [1, 2, 3], "132 comes straight after 123."),
           ([[1, 2, 3]], [3, 2, 1], "This is the first arrangement, so it wraps round to the last."),
           ([[2, 1, 3]], [1, 3, 2], "")],
 tests=[[[1]], [[1, 1]], [[2, 1]], [[1, 2]], [[1, 1, 2]], [[3, 2, 1]]],
 gen=[{"seed": 6161, "count": 2, "args": [arr(100000, -1000000000, 1000000000)]},
      {"seed": 6162, "count": 1, "args": [arr(100000, 1, 3)]},
      {"seed": 6163, "count": 1, "args": [arr(100000, 1, 1)]},
      {"seed": 6164, "count": 1, "args": [arr(100000, 1, 1000000000, sorted=True)]}],
 cross=[{"seed": 961, "count": 250, "args": [arrr(1, 9, 1, 4)]},
        {"seed": 962, "count": 150, "args": [arrr(1, 7, -2, 2)]}],
 ref="""
    public void prevPermutation(int[] nums) {
        int n = nums.length, i = n - 2;
        while (i >= 0 && nums[i] <= nums[i + 1]) i--;             // the last place that can be made smaller
        if (i >= 0) {
            int j = n - 1;
            while (nums[j] >= nums[i]) j--;                       // the largest value still below it
            int t = nums[i];
            nums[i] = nums[j];
            nums[j] = t;
        }
        for (int from = i + 1, to = n - 1; from < to; from++, to--) {   // then the biggest possible tail
            int t = nums[from];
            nums[from] = nums[to];
            nums[to] = t;
        }
    }""",
 brute="""
    public void prevPermutation(int[] nums) {
        // flipping the sign of every value flips the order, so the previous arrangement
        // of nums is the next arrangement of its negation
        for (int i = 0; i < nums.length; i++) nums[i] = -nums[i];
        nextPermutation(nums);
        for (int i = 0; i < nums.length; i++) nums[i] = -nums[i];
    }

    private void nextPermutation(int[] nums) {
        int n = nums.length, i = n - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = n - 1;
            while (nums[j] <= nums[i]) j--;
            int t = nums[i];
            nums[i] = nums[j];
            nums[j] = t;
        }
        for (int from = i + 1, to = n - 1; from < to; from++, to--) {
            int t = nums[from];
            nums[from] = nums[to];
            nums[to] = t;
        }
    }""")

prob(slug="next-bigger-number", stage=3, title="Next Number With the Same Digits", difficulty="Medium",
 whats="Next Arrangement applied to the digits of a number: the same search for the last rise, the same swap and the same reversal, with the answer read back as a number.",
 f=fn("nextBigger", "long", ("long", "n")),
 statement="""
A ticket machine prints numbers and can reprint the same digits in any order. A clerk wants the smallest ticket number that is **strictly larger** than the one in hand and uses exactly the same digits.

Return that number, or `-1` if the digits cannot be rearranged into anything larger.
""", constraints=["1 <= n <= 10^18", "n has no leading zeros"],
 hints=["Which earlier rung does exactly this job, if you think of the number as a row of digits?",
        "Reading the digits from the right, when do you know a larger arrangement exists?",
        "After the swap, what should be done with the digits to the right so the result is the smallest of all the larger ones?"],
 trigger="“Next larger number with the same digits” → the next-arrangement walk over the digit string.",
 examples=[([158], 185, "Swapping the last two digits gives the next number up."),
           ([321], -1, "The digits are already in their largest order."),
           ([120], 201, "")],
 tests=[[1], [10], [11], [1000000000000000000], [999999999999999999], [230241]],
 gen=[{"seed": 6171, "count": 1, "args": [K(987654321987654321)]},
      {"seed": 6172, "count": 1, "args": [K(123456789123456789)]},
      {"seed": 6173, "count": 1, "args": [I(1, 2000000000)]},
      {"seed": 6174, "count": 1, "args": [K(999999999999999999)]}],
 cross=[{"seed": 971, "count": 250, "args": [I(1, 100000)]},
        {"seed": 972, "count": 150, "args": [I(1, 999)]},
        {"seed": 973, "count": 60, "args": [I(1, 9)]}],
 ref="""
    public long nextBigger(long n) {
        char[] d = Long.toString(n).toCharArray();
        int i = d.length - 2;
        while (i >= 0 && d[i] >= d[i + 1]) i--;                   // the last digit with a bigger one to its right
        if (i < 0) return -1;
        int j = d.length - 1;
        while (d[j] <= d[i]) j--;                                 // the smallest digit still above it
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
        for (int from = i + 1, to = d.length - 1; from < to; from++, to--) {   // smallest possible tail
            char c = d[from];
            d[from] = d[to];
            d[to] = c;
        }
        return Long.parseLong(new String(d));
    }""",
 brute="""
    public long nextBigger(long n) {
        char[] d = Long.toString(n).toCharArray();
        for (int i = d.length - 2; i >= 0; i--) {                 // rightmost place that can be raised
            int pick = -1;
            for (int j = i + 1; j < d.length; j++)
                if (d[j] > d[i] && (pick < 0 || d[j] <= d[pick])) pick = j;
            if (pick < 0) continue;
            char t = d[i];
            d[i] = d[pick];
            d[pick] = t;
            char[] tail = Arrays.copyOfRange(d, i + 1, d.length);
            Arrays.sort(tail);                                    // sorting the tail makes it the smallest
            System.arraycopy(tail, 0, d, i + 1, tail.length);
            return Long.parseLong(new String(d));
        }
        return -1;
    }""")

# ============================== Stage 4: two sequences ==============================
prob(slug="compare-versions", stage=4, title="Compare Two Versions", difficulty="Easy",
 whats="Same After Backspaces walked two strings with a pointer each, decoding as it went; here each pointer decodes the next dotted part into a number before the comparison.",
 f=fn("compareVersions", "int", ("String", "a"), ("String", "b")),
 statement="""
A package manager compares version strings such as `"1.02.3"`. The parts between the dots are compared as numbers, so leading zeros make no difference, and a version with fewer parts is read as if the missing parts were `0`.

Return `-1` if `a` comes before `b`, `1` if `a` comes after `b`, and `0` if they describe the same version.
""", constraints=["1 <= a.length <= 500", "1 <= b.length <= 500",
                  "a and b consist of digits and '.'",
                  "every part holds between 1 and 9 digits, and neither string starts or ends with '.'"],
 hints=["The strings may have different numbers of parts. What should happen once one of them runs out?",
        "What turns the characters of one part into the number it stands for?",
        "Why does comparing the parts as text go wrong — what pair of versions would it get wrong?"],
 trigger="“Compare two dotted / segmented strings” → a pointer per string, decoding one segment at a time.",
 examples=[(["1.02.3", "1.2.3"], 0, "Leading zeros do not count, so the two read the same."),
           (["1.0", "1"], 0, "The missing part counts as zero."),
           (["1.10", "1.9"], 1, "Ten is more than nine, even though 9 looks bigger as text.")],
 tests=[["0", "0"], ["1", "2"], ["2", "1"], ["1.0.0", "1"], ["0.1", "1.0"], ["1.01", "1.001"]],
 gen=[{"seed": 6181, "count": 2, "args": [version(400), version(400)]},
      {"seed": 6182, "count": 1, "args": [version(500, 3), version(500, 3)]},
      {"seed": 6183, "count": 1, "args": [version(60, 9), version(480, 9)]}],
 cross=[{"seed": 981, "count": 250, "args": [version_r(1, 10, 3), version_r(1, 10, 3)]},
        {"seed": 982, "count": 150, "args": [version_r(1, 6, 2), version_r(1, 6, 2)]}],
 ref="""
    public int compareVersions(String a, String b) {
        int i = 0, j = 0;
        while (i < a.length() || j < b.length()) {
            long x = 0, y = 0;                                    // a part that has run out counts as zero
            while (i < a.length() && a.charAt(i) != '.') x = x * 10 + (a.charAt(i++) - '0');
            while (j < b.length() && b.charAt(j) != '.') y = y * 10 + (b.charAt(j++) - '0');
            if (x != y) return x < y ? -1 : 1;
            i++;                                                  // step over the dot, or past the end
            j++;
        }
        return 0;
    }""",
 brute="""
    public int compareVersions(String a, String b) {
        String[] left = a.split("\\\\."), right = b.split("\\\\.");
        for (int k = 0; k < Math.max(left.length, right.length); k++) {
            long x = k < left.length ? Long.parseLong(left[k]) : 0;
            long y = k < right.length ? Long.parseLong(right[k]) : 0;
            if (x != y) return x < y ? -1 : 1;
        }
        return 0;
    }""")

prob(slug="interval-union", stage=4, title="Union of Two Timetables", difficulty="Medium",
 whats="Where Two Timetables Overlap kept only what the two lists share; this keeps everything either of them covers, so the pointer that moves is whichever list offers the earlier start.",
 f=fn("intervalUnion", "int[][]", ("int[][]", "a"), ("int[][]", "b")),
 statement="""
Two engineers each hand in a list of the periods they are on call, written as `[start, end]` with both ends included. Within one list the periods are sorted and never touch each other.

Return the combined cover as few sorted, separate periods: periods that overlap **or merely touch** are reported as one, so `[1, 3]` and `[3, 5]` become `[1, 5]`, while `[1, 3]` and `[4, 5]` stay apart.
""", constraints=["1 <= a.length <= 10^5", "1 <= b.length <= 10^5",
                  "0 <= start <= end <= 10^9",
                  "within each list the periods are sorted by start and do not overlap or touch"],
 hints=["Which of the two lists offers the period that must be reported first?",
        "You are holding the period you reported last. When does the next one join on to it instead of starting afresh?",
        "Joining on may or may not push the end further out. Which end should the joined period keep?"],
 trigger="“Union of two sorted interval lists” → merge-walk them, extending the last period when the next one touches it.",
 examples=[([[[1, 3]], [[2, 5]]], [[1, 5]], "They overlap, so they report as one period."),
           ([[[1, 3]], [[3, 5]]], [[1, 5]], "They touch at 3, so they join up."),
           ([[[1, 3]], [[5, 6]]], [[1, 3], [5, 6]], "")],
 tests=[[[[0, 0]], [[0, 0]]], [[[1, 2]], [[3, 4]]], [[[1, 10]], [[2, 3]]], [[[1, 2], [5, 6]], [[3, 4]]],
        [[[0, 1000000000]], [[5, 6]]], [[[1, 2]], [[2, 3]]]],
 gen=[{"seed": 6191, "count": 2, "args": [intervals(100000, 20, 20), intervals(100000, 20, 20)]},
      {"seed": 6192, "count": 1, "args": [intervals(100000, 2, 40), intervals(100000, 2, 40)]},
      {"seed": 6193, "count": 1, "args": [intervals(100000, 1000, 5), intervals(100000, 1000, 5)]}],
 cross=[{"seed": 991, "count": 250, "args": [intervals(5, 4, 4), intervals(5, 4, 4)]},
        {"seed": 992, "count": 150, "args": [intervals(3, 2, 3), intervals(3, 2, 3)]}],
 ref="""
    public int[][] intervalUnion(int[][] a, int[][] b) {
        List<int[]> out = new ArrayList<>();
        int i = 0, j = 0;
        while (i < a.length || j < b.length) {
            int[] next;                                           // whichever list starts earlier goes next
            if (j == b.length || (i < a.length && a[i][0] <= b[j][0])) next = a[i++];
            else next = b[j++];
            int[] last = out.isEmpty() ? null : out.get(out.size() - 1);
            // touching counts as joined, so the test is <= on the end, not <
            if (last != null && next[0] <= last[1]) last[1] = Math.max(last[1], next[1]);
            else out.add(new int[]{next[0], next[1]});
        }
        return out.toArray(new int[0][]);
    }""",
 brute="""
    public int[][] intervalUnion(int[][] a, int[][] b) {
        List<int[]> all = new ArrayList<>();                      // pile both lists up and sort from scratch
        for (int[] p : a) all.add(new int[]{p[0], p[1]});
        for (int[] p : b) all.add(new int[]{p[0], p[1]});
        all.sort((p, q) -> Integer.compare(p[0], q[0]));
        List<int[]> out = new ArrayList<>();
        for (int[] p : all) {
            if (!out.isEmpty() && p[0] <= out.get(out.size() - 1)[1]) {
                int[] last = out.get(out.size() - 1);
                last[1] = Math.max(last[1], p[1]);
            } else out.add(p);
        }
        return out.toArray(new int[0][]);
    }""")

prob(slug="common-in-three", stage=4, title="In All Three Lists", difficulty="Easy",
 whats="Closest Pair From Two Lists advanced whichever pointer was lagging; with three lists the same rule reads: move every pointer that is not already showing the largest of the three.",
 f=fn("commonInThree", "int[]", ("int[]", "a"), ("int[]", "b"), ("int[]", "c")),
 statement="""
Three shops each send a sorted list of the product codes they stock, repeats and all. A code is worth advertising only if all three shops stock it.

Return those codes in increasing order, each listed once. All three lists are already in non-decreasing order.
""", constraints=["1 <= a.length, b.length, c.length <= 2 * 10^5",
                  "-10^9 <= values <= 10^9", "a, b and c are in non-decreasing order"],
 hints=["Look at the three front entries. If they are not all the same, which of them can never be the answer?",
        "So which pointers should move, and which should stay put?",
        "A code can appear several times in a list. What stops it being reported twice?"],
 trigger="“Common to several sorted lists” → one pointer each, advancing everything behind the current largest.",
 examples=[([[1, 2, 3], [2, 3, 4], [2, 3, 5]], [2, 3], "Only 2 and 3 are stocked everywhere."),
           ([[1], [2], [3]], [], ""),
           ([[1, 1, 2], [1, 2], [1, 2, 2]], [1, 2], "Each shared code is listed once, however often it occurs.")],
 tests=[[[1], [1], [1]], [[1], [1], [2]], [[0, 0], [0], [0, 0, 0]], [[1, 2, 3], [1, 2, 3], [1, 2, 3]],
        [[-5, 0, 5], [-5, 5], [0, 5]], [[1, 1, 1], [1, 1], [1]]],
 gen=[{"seed": 6201, "count": 2, "args": [arr(200000, 1, 1000, sorted=True), arr(200000, 1, 1000, sorted=True),
                                          arr(200000, 1, 1000, sorted=True)]},
      {"seed": 6202, "count": 1, "args": [arr(200000, 1, 1, sorted=True), arr(200000, 1, 1, sorted=True),
                                          arr(200000, 1, 1, sorted=True)]},
      {"seed": 6203, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True),
                                          arr(200000, 1, 1000000000, sorted=True),
                                          arr(200000, 1, 1000000000, sorted=True)]}],
 cross=[{"seed": 1001, "count": 250, "args": [arrr(1, 8, 1, 5, sorted=True), arrr(1, 8, 1, 5, sorted=True),
                                              arrr(1, 8, 1, 5, sorted=True)]},
        {"seed": 1002, "count": 150, "args": [arrr(1, 6, 1, 3, sorted=True), arrr(1, 6, 1, 3, sorted=True),
                                              arrr(1, 6, 1, 3, sorted=True)]}],
 ref="""
    public int[] commonInThree(int[] a, int[] b, int[] c) {
        List<Integer> all = new ArrayList<>();
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length && k < c.length) {
            int top = Math.max(a[i], Math.max(b[j], c[k]));
            if (a[i] == top && b[j] == top && c[k] == top) {
                if (all.isEmpty() || all.get(all.size() - 1) != top) all.add(top);   // once each
                i++;
                j++;
                k++;
            } else {                                              // everything behind the leader moves up
                if (a[i] < top) i++;
                if (b[j] < top) j++;
                if (c[k] < top) k++;
            }
        }
        int[] out = new int[all.size()];
        for (int t = 0; t < out.length; t++) out[t] = all.get(t);
        return out;
    }""",
 brute="""
    public int[] commonInThree(int[] a, int[] b, int[] c) {
        Set<Integer> inA = new TreeSet<>();                       // three sets and an intersection
        for (int x : a) inA.add(x);
        Set<Integer> inB = new HashSet<>();
        for (int x : b) inB.add(x);
        Set<Integer> inC = new HashSet<>();
        for (int x : c) inC.add(x);
        inA.retainAll(inB);
        inA.retainAll(inC);
        int[] out = new int[inA.size()];
        int at = 0;
        for (int x : inA) out[at++] = x;
        return out;
    }""")

prob(slug="cross-pairs-at-most", stage=4, title="Cross Pairs Under a Total", difficulty="Medium",
 whats="Count Pairs Below a Total with the two pointers in different lists: one starts at the front of a and the other at the BACK of b, and a fitting pair ticks off everything b still has to the left.",
 f=fn("countCrossAtMost", "long", ("int[]", "a"), ("int[]", "b"), ("long", "t")),
 statement="""
A caterer pairs one starter with one pudding and must keep the combined calories within a limit. Both menus are listed in increasing order of calories.

Count the pairs `(i, j)` with `a[i] + b[j]` at most `t`.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "-10^9 <= a[i], b[j] <= 10^9", "-4 * 10^9 <= t <= 4 * 10^9",
                  "a and b are in non-decreasing order"],
 hints=["Take the lightest starter. How many puddings go with it, and where do they sit in the second menu?",
        "Now move to the next starter up. Can the number of puddings that fit ever grow?",
        "So which way does the second pointer ever travel?"],
 trigger="“Count cross pairs under a limit in two sorted lists” → walk one list forwards and the other backwards, never resetting.",
 examples=[([[1, 2], [1, 3], 4], 3, "1+1, 1+3 and 2+1 come in at or under 4; 2+3 does not."),
           ([[5], [5], 1], 0, ""),
           ([[1], [1], 2], 1, "")],
 tests=[[[1], [1], 2], [[1], [1], 1], [[0, 0], [0, 0], 0], [[-5, 5], [-5, 5], 0],
        [[1, 2, 3], [1, 2, 3], 100], [[-1000000000], [-1000000000], -2000000000]],
 gen=[{"seed": 6211, "count": 1, "args": [arr(200000, -1000000000, 1000000000, sorted=True),
                                          arr(200000, -1000000000, 1000000000, sorted=True), K(0)]},
      {"seed": 6212, "count": 1, "args": [arr(200000, 1, 1000000, sorted=True),
                                          arr(200000, 1, 1000000, sorted=True), K(1000000)]},
      {"seed": 6213, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True),
                                          arr(200000, 1, 1000000000, sorted=True), K(4000000000)]},
      {"seed": 6214, "count": 1, "args": [arr(200000, 7, 7, sorted=True), arr(200000, 7, 7, sorted=True),
                                          K(13)]}],
 cross=[{"seed": 1011, "count": 250, "args": [arrr(1, 10, -8, 8, sorted=True),
                                              arrr(1, 10, -8, 8, sorted=True), I(-16, 16)]},
        {"seed": 1012, "count": 150, "args": [arrr(1, 8, -3, 3, sorted=True),
                                              arrr(1, 8, -3, 3, sorted=True), I(-6, 6)]}],
 ref="""
    public long countCrossAtMost(int[] a, int[] b, long t) {
        long pairs = 0;
        int j = b.length - 1;
        for (int i = 0; i < a.length; i++) {
            // a only grows, so the last pudding that fits can only move left
            while (j >= 0 && (long) a[i] + b[j] > t) j--;
            if (j < 0) break;
            pairs += j + 1;                                       // everything up to j fits with this starter
        }
        return pairs;
    }""",
 brute="""
    public long countCrossAtMost(int[] a, int[] b, long t) {
        long pairs = 0;
        for (int x : a)
            for (int y : b)
                if ((long) x + y <= t) pairs++;
        return pairs;
    }""")

# ============================== Stage 5: mixed review ==============================
prob(slug="longest-mountain", stage=5, title="The Longest Climb and Descent", difficulty="Medium",
 whats="Mixed review: Trapped Rain's habit of asking what lies to the left and to the right of a position, here applied to a peak that you then grow outwards in both directions.",
 f=fn("longestMountain", "int", ("int[]", "heights")),
 statement="""
A surveyor has the height of the ground at each step along a path. A **ridge** is a stretch of consecutive steps that climbs strictly upwards for a while and then falls strictly downwards, with at least one step of climb and at least one step of descent.

Return the number of steps in the longest ridge, or `0` if the path has none.
""", constraints=["1 <= heights.length <= 2 * 10^5", "-10^9 <= heights[i] <= 10^9"],
 hints=["A ridge has exactly one highest point. What does that point look like compared with its two neighbours?",
        "Once you have found such a point, how far does the ridge reach on each side?",
        "After measuring one ridge, where is it safe to carry on looking from?"],
 trigger="“Longest up-then-down stretch” → find each peak and grow outwards while the slope holds.",
 examples=[([[1, 3, 2]], 3, "Up one step, down one step."),
           ([[1, 2, 3]], 0, "It never comes back down."),
           ([[2, 1, 4, 7, 3, 2, 5]], 5, "The stretch 1, 4, 7, 3, 2 climbs and then falls.")],
 tests=[[[1]], [[1, 2]], [[1, 2, 1]], [[1, 1, 1]], [[5, 4, 3, 2, 1]], [[0, 1, 0, 1, 0]]],
 gen=[{"seed": 6221, "count": 1, "args": [arr(200000, 1, 3)]},
      {"seed": 6222, "count": 1, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 6223, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 6224, "count": 1, "args": [arr(200000, 1, 2)]}],
 cross=[{"seed": 1021, "count": 250, "args": [arrr(1, 12, 1, 4)]},
        {"seed": 1022, "count": 150, "args": [arrr(1, 8, 1, 3)]}],
 ref="""
    public int longestMountain(int[] heights) {
        int n = heights.length, best = 0, i = 1;
        while (i < n - 1) {
            if (heights[i - 1] < heights[i] && heights[i] > heights[i + 1]) {    // a peak
                int left = i - 1, right = i + 1;
                while (left > 0 && heights[left - 1] < heights[left]) left--;
                while (right < n - 1 && heights[right] > heights[right + 1]) right++;
                best = Math.max(best, right - left + 1);
                i = right;                                        // nothing inside this ridge starts another
            } else i++;
        }
        return best;
    }""",
 brute="""
    public int longestMountain(int[] heights) {
        int best = 0;
        for (int start = 0; start < heights.length; start++)      // test the shape of every stretch
            for (int end = start + 2; end < heights.length; end++)
                if (isRidge(heights, start, end)) best = Math.max(best, end - start + 1);
        return best;
    }

    private boolean isRidge(int[] h, int start, int end) {
        int k = start;
        while (k < end && h[k] < h[k + 1]) k++;
        if (k == start || k == end) return false;                 // it must climb, and must not climb throughout
        while (k < end && h[k] > h[k + 1]) k++;
        return k == end;
    }""")

prob(slug="shortest-unsorted-window", stage=5, title="The Window That Needs Sorting", difficulty="Medium",
 whats="Mixed review: Squares of a Sorted List read an array from both ends at once; here two sweeps carry a running maximum in from the left and a running minimum in from the right.",
 f=fn("shortestUnsorted", "int", ("int[]", "nums")),
 statement="""
A shelf of books is nearly in order. A librarian wants to pull out one unbroken run of books, sort just that run, and put it back so that the whole shelf ends up in non-decreasing order.

Return the length of the shortest run that would do, or `0` if the shelf is already in order.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Walk from the left keeping the largest book seen so far. What does it mean when a book is smaller than that?",
        "Which of those out-of-place books tells you where the run has to end?",
        "What does the matching walk from the right tell you?"],
 trigger="“Shortest run that needs sorting” → sweep both ways, tracking the running max and the running min.",
 examples=[([[1, 3, 2, 4]], 2, "Sorting just the 3 and the 2 puts the whole shelf right."),
           ([[1, 2, 3]], 0, "It is already in order."),
           ([[3, 2, 1]], 3, "")],
 tests=[[[1]], [[1, 1]], [[2, 1]], [[1, 2, 3, 4]], [[1, 3, 2, 2, 2]], [[5, 4, 3, 2, 1]]],
 gen=[{"seed": 6231, "count": 1, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 6232, "count": 1, "args": [arr(200000, 1, 1000000, sorted=True)]},
      {"seed": 6233, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 6234, "count": 1, "args": [arr(200000, 1, 5)]}],
 cross=[{"seed": 1031, "count": 250, "args": [arrr(1, 12, 1, 5)]},
        {"seed": 1032, "count": 150, "args": [arrr(1, 8, -3, 3)]}],
 ref="""
    public int shortestUnsorted(int[] nums) {
        int n = nums.length, end = -1, start = 0;
        int highest = nums[0];
        for (int i = 1; i < n; i++) {                             // anything under the running max is misplaced
            highest = Math.max(highest, nums[i]);
            if (nums[i] < highest) end = i;
        }
        if (end < 0) return 0;
        int lowest = nums[n - 1];
        for (int i = n - 2; i >= 0; i--) {                         // and anything over the running min is too
            lowest = Math.min(lowest, nums[i]);
            if (nums[i] > lowest) start = i;
        }
        return end - start + 1;
    }""",
 brute="""
    public int shortestUnsorted(int[] nums) {
        int[] tidy = nums.clone();                                // sort a copy and see where they differ
        Arrays.sort(tidy);
        int start = 0, end = nums.length - 1;
        while (start < nums.length && nums[start] == tidy[start]) start++;
        while (end > start && nums[end] == tidy[end]) end--;
        return start >= nums.length ? 0 : end - start + 1;
    }""")

prob(slug="trim-matching-ends", stage=5, title="Trimming Both Ends", difficulty="Medium",
 whats="Mixed review: the inward squeeze of Palindrome After Cleaning, except a match does not step one place — it eats the whole run of that character off both ends at once.",
 f=fn("minLengthAfterTrims", "int", ("String", "s")),
 statement="""
A tape of letters is trimmed by repeating this step for as long as it applies: if the first and the last character are the same letter, and they are not the same single character, cut away the whole run of that letter from the front and the whole run of it from the back.

Return the length of what is left when no further step applies.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["What exactly has to be true before a step can happen at all?",
        "When it does happen, how much comes off the front — one character, or more?",
        "When does the trimming stop, and what is left in the middle?"],
 trigger="“Trim equal runs off both ends until you cannot” → one pointer at each end, each eating a whole run.",
 examples=[(["abba"], 0, "The a's come off, then the b's match too and come off as well."),
           (["abc"], 3, "The two ends already differ, so nothing happens."),
           (["abcba"], 1, "After the a's and then the b's, a single c is left in the middle.")],
 tests=[["a"], ["aa"], ["ab"], ["aba"], ["abab"], ["bbaaaabb"]],
 gen=[{"seed": 6241, "count": 1, "args": [near_pal(200000, "abc", 0)]},
      {"seed": 6242, "count": 1, "args": [S(200000, "abc")]},
      {"seed": 6243, "count": 1, "args": [S(200000, "a")]},
      {"seed": 6244, "count": 1, "args": [near_pal(200000, "ab", 1)]}],
 cross=[{"seed": 1041, "count": 250, "args": [Sr(1, 12, "ab")]},
        {"seed": 1042, "count": 150, "args": [near_pal_r(1, 10, "abc", 1)]}],
 ref="""
    public int minLengthAfterTrims(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right && s.charAt(left) == s.charAt(right)) {
            char c = s.charAt(left);
            while (left <= right && s.charAt(left) == c) left++;      // the whole run off the front
            while (right >= left && s.charAt(right) == c) right--;    // and the whole run off the back
        }
        return right - left + 1;
    }""",
 brute="""
    public int minLengthAfterTrims(String s) {
        StringBuilder tape = new StringBuilder(s);                   // actually cut the tape up, step by step
        while (tape.length() > 1 && tape.charAt(0) == tape.charAt(tape.length() - 1)) {
            char c = tape.charAt(0);
            while (tape.length() > 0 && tape.charAt(0) == c) tape.deleteCharAt(0);
            while (tape.length() > 0 && tape.charAt(tape.length() - 1) == c)
                tape.deleteCharAt(tape.length() - 1);
        }
        return tape.length();
    }""")

prob(slug="two-squares", stage=5, title="Sum of Two Squares", difficulty="Medium",
 whats="Mixed review: Pair With a Given Sum, Sorted over a list nobody wrote down — the squares from 0 upwards are already in order, so the two ends can squeeze towards each other.",
 f=fn("isTwoSquares", "boolean", ("long", "c")),
 statement="""
A tiler wants to lay `c` identical tiles out as two perfect squares, and is allowed to make either square empty.

Return `true` if there are whole numbers `a` and `b`, both at least `0`, with `a * a + b * b == c`.
""", constraints=["1 <= c <= 10^16",
                  "c is too large for a double to hold every whole number exactly, so square roots must be checked with integer arithmetic"],
 hints=["If you fixed one of the two squares, what would you have to recognise about what is left?",
        "The squares 0, 1, 4, 9, … come in order. Which earlier rung works on an ordered list like that?",
        "Where should the two ends start, and why is `Math.sqrt` on its own not safe here?"],
 trigger="“Is it a sum of two squares?” → two pointers over 0 … floor(sqrt(c)), with an exact integer square root.",
 examples=[([5], True, "5 is 1 squared plus 2 squared."),
           ([3], False, ""),
           ([4], True, "4 is 0 squared plus 2 squared.")],
 tests=[[1], [2], [3], [7], [10000000000000000], [9999999999999999]],
 gen=[{"seed": 6251, "count": 1, "args": [K(9999999999999999)]},
      {"seed": 6252, "count": 1, "args": [K(10000000000000000)]},
      {"seed": 6253, "count": 1, "args": [K(9999999999999998)]},
      {"seed": 6254, "count": 1, "args": [I(1, 2000000000)]}],
 cross=[{"seed": 1051, "count": 250, "args": [I(1, 400)]},
        {"seed": 1052, "count": 150, "args": [I(1, 100000)]},
        {"seed": 1053, "count": 60, "args": [I(1, 10)]}],
 ref="""
    public boolean isTwoSquares(long c) {
        long low = 0, high = integerSqrt(c);
        while (low <= high) {
            long sum = low * low + high * high;
            if (sum == c) return true;
            if (sum < c) low++;
            else high--;
        }
        return false;
    }

    private long integerSqrt(long c) {
        long r = (long) Math.sqrt((double) c);                    // a double is only a starting guess,
        while (r > 0 && r * r > c) r--;                           // so it gets corrected both ways by hand
        while ((r + 1) * (r + 1) <= c) r++;
        return r;
    }""",
 brute="""
    public boolean isTwoSquares(long c) {
        for (long a = 0; a * a <= c; a++) {                       // try every first square and search for the other
            long rest = c - a * a;
            long lo = 0, hi = 2000000000L;
            while (lo <= hi) {                                    // binary search for an exact square root
                long mid = (lo + hi) >>> 1;
                long square = mid * mid;
                if (square == rest) return true;
                if (square < rest) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }""")


# ---------------------------------------------------------------- writing and renumbering
# Matched and rewritten on BYTES: the existing problem.json files use CRLF, and a text-mode round trip
# would quietly rewrite every line ending in the file instead of just this one number.
ORDER_LINE = re.compile(rb'^( "order": )\d+(,\r?)$', re.M)

def write_new(d, p, order):
    meta = {"slug": p["slug"], "topic": "two-pointers", "stage": p["stage"], "order": order, "title": p["title"],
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
