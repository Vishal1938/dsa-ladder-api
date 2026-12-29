"""Practice expansion for the Arrays & Hashing problem book: +26 rungs, then the whole book is renumbered.

Run:  python3 tools/book_hashing_practice.py

The 25 problems the book already had are NOT regenerated - user progress is keyed by slug, so their slug,
statement, solutions and tests must stay exactly as they are. For those this script changes two things only:
the `"order"` line of problem.json (a targeted line rewrite done on BYTES, so the file's CRLF endings and every
other byte survive untouched) and the NN- prefix of the directory.

New rungs are inserted at the positions below and come in four kinds: TWIN (same idea, new disguise), BRIDGE (a
smaller step before a harder rung), NEW (a pattern the book did not have) and REVIEW (stage 5, whose statements
say nothing about which idea applies). Every new whatsNew names the earlier rung it repeats or extends - that
link is the point of the expansion.
"""
import json, os, re, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "hashing")

# ---------------------------------------------------------------- the whole book, in final order
BOOK = [
    (0, ["seen-before", "duplicate-within-k", "first-repeat", "pair-with-sum", "pair-with-difference",
         "count-equal-pairs", "letter-budget", "common-elements", "count-pairs-with-sum",
         "count-pairs-with-diff", "distinct-in-windows"]),
    (1, ["same-letters", "close-words", "letter-groups", "shift-groups", "pattern-match",
         "pattern-signature-count", "top-k-frequent", "top-k-words", "sort-by-frequency",
         "matching-row-column", "flip-to-equal-rows"]),
    (2, ["missing-numbers", "missing-and-repeated", "repeated-numbers", "first-missing-in-range",
         "smallest-missing-positive", "longest-run", "longest-with-diff"]),
    (3, ["pairs-divisible", "steady-pairs", "mirror-pairs", "digit-sum-pair", "digit-anagram-pairs",
         "same-shape-rectangles", "cross-list-pairs", "four-lists-zero"]),
    (4, ["product-except-self", "water-level", "majority-vote", "majority-or-none", "rotate-right",
         "reverse-words", "spiral-walk", "spiral-fill", "turn-the-grid", "diagonal-zigzag"]),
    (5, ["double-exists", "fair-swap", "unique-letter-counts", "equal-distance-triples"]),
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

def upto_n(n, offset=0):
    """Values in 1..n (+ offset) - the shape the "array is the hash table" problems need."""
    return {"kind": "intArray", "n": n, "min": 1, "maxIsN": True, "maxOffset": offset}

def upto_n_r(nmin, nmax):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": 1, "maxIsN": True}

def one_twice(n):
    """A permutation of 1..n with one value doubled up and one missing (see docs/AUTHORING.md)."""
    return {"kind": "permutationWithRepeat", "n": n}

def one_twice_r(nmin, nmax):
    return {"kind": "permutationWithRepeat", "nMin": nmin, "nMax": nmax}

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def S(n, alpha):
    return {"kind": "string", "n": n, "alphabet": alpha}

def Sr(nmin, nmax, alpha):
    return {"kind": "string", "nMin": nmin, "nMax": nmax, "alphabet": alpha}

def line(n, minword, maxword, alpha="abcdefghijklmnopqrstuvwxyz"):
    """Words joined by single spaces, as one string (see docs/AUTHORING.md)."""
    return {"kind": "sentence", "n": n, "minWord": minword, "maxWord": maxword, "alphabet": alpha}

def line_r(nmin, nmax, minword, maxword, alpha="abcdefghijklmnopqrstuvwxyz"):
    return {"kind": "sentence", "nMin": nmin, "nMax": nmax, "minWord": minword, "maxWord": maxword,
            "alphabet": alpha}

def choice(n, values):
    return {"kind": "choiceArray", "n": n, "values": values}

def choice_r(nmin, nmax, values):
    return {"kind": "choiceArray", "nMin": nmin, "nMax": nmax, "values": values}

def words(n, minlen, maxlen, alpha):
    return {"kind": "wordArray", "n": n, "minLen": minlen, "maxLen": maxlen, "alphabet": alpha}

def words_r(nmin, nmax, minlen, maxlen, alpha):
    return {"kind": "wordArray", "nMin": nmin, "nMax": nmax, "minLen": minlen, "maxLen": maxlen,
            "alphabet": alpha}

def shuffled(of, flip, alpha):
    return {"kind": "shuffleOf", "of": of, "flip": flip, "alphabet": alpha}

def grid(rows, cols, lo, hi):
    return {"kind": "intMatrix", "rows": rows, "cols": cols, "min": lo, "max": hi}

WIDE = "abcdefghijklmnopqrstuvwxyz"

# ============================== Stage 0: remember what you've seen ==============================
prob(slug="duplicate-within-k", stage=0, title="Duplicate Nearby", difficulty="Easy",
 whats="Seen Before? asked only whether a value came back; swapping its set for a map of each value's LAST index also tells you how long ago, which is what a window needs.",
 f=fn("nearbyDuplicate", "boolean", ("int[]", "nums"), ("int", "k")),
 statement="""
A supermarket till logs the id of every item scanned, in order. Scanning the same item twice far apart in a long shop is normal; scanning it twice in quick succession is what the fraud team wants flagged.

Return `true` if there are two positions `i < j` with `nums[i] == nums[j]` and `j - i <= k`, and `false` otherwise.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9", "0 <= k <= 2 * 10^5"],
 hints=["Seen Before? kept a set of the values it had met. What does a set fail to tell you once the question mentions how far apart the two scans are?",
        "For the item at position j, which earlier position of the same id is the only one worth remembering?",
        "When you meet an id you have seen before and it is too far back to count, what should the map hold afterwards?"],
 trigger="“The same value twice, but within k places” → a map from value to its most recent index.",
 examples=[([[1, 2, 3, 1], 3], True, "The two 1s sit three scans apart, which is within the limit."),
           ([[1, 2, 3, 1], 2], False, "The only repeat is three scans apart, which is too far."),
           ([[4, 4], 1], True, "")],
 tests=[[[1], 0], [[1, 1], 0], [[1, 1], 1], [[1, 2, 1], 1], [[-5, 5, -5], 2], [[7, 7, 7], 1]],
 # distinct values mean there is no repeat to find at all, so a nested loop never gets to stop early
 gen=[{"seed": 5001, "count": 1, "args": [arr(200000, -1000000000, 1000000000, distinct=True), K(200000)]},
      {"seed": 5002, "count": 1, "args": [arr(200000, -1000000000, 1000000000, distinct=True), K(100000)]},
      {"seed": 5003, "count": 1, "args": [arr(200000, 1, 1000000000), K(200000)]},
      {"seed": 5004, "count": 1, "args": [arr(200000, 1, 100), K(1)]}],
 cross=[{"seed": 501, "count": 250, "args": [arrr(1, 12, -6, 6), I(0, 12)]},
        {"seed": 502, "count": 150, "args": [arrr(1, 8, -3, 3), I(0, 8)]}],
 ref="""
    public boolean nearbyDuplicate(int[] nums, int k) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        for (int j = 0; j < nums.length; j++) {
            Integer seen = lastAt.put(nums[j], j);       // put hands back the index this id had before
            if (seen != null && j - seen <= k) return true;
        }
        return false;
    }""",
 brute="""
    public boolean nearbyDuplicate(int[] nums, int k) {
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (j - i <= k && nums[i] == nums[j]) return true;
        return false;
    }""")

prob(slug="common-elements", stage=0, title="What Both Lists Hold", difficulty="Easy",
 whats="Letter Budget's tally-then-spend, with numbers instead of letters: count one side, then spend from the other so a value kept twice over there can only be taken twice over here.",
 f=fn("commonElements", "int[]", ("int[]", "a"), ("int[]", "b")),
 statement="""
Two stockrooms each send in a list of the part numbers on their shelves, repeats and all. A part can be shipped as a matched pair only while both rooms still have a copy of it left.

Return the part numbers both lists hold, counted with repeats: a part held twice in `a` and three times in `b` appears **twice** in the answer. Return them in increasing order, and return an empty array if the lists have nothing in common.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "-10^9 <= a[i], b[i] <= 10^9"],
 hints=["Does the order the parts arrive in matter at all for deciding which ones match?",
        "If you tallied up one of the lists first, what would you then do while walking the other?",
        "A part the first room holds twice must not be matched three times. What has to happen to the tally as you spend it?"],
 trigger="“What do both lists hold, repeats included?” → tally one side, then spend it down while scanning the other.",
 examples=[([[1, 2, 2, 3], [2, 2, 2, 4]], [2, 2], "Both rooms hold the 2: one has two and the other three, so two pairs can be shipped."),
           ([[1], [2]], [], "Nothing is held by both."),
           ([[5, 5], [5]], [5], "")],
 tests=[[[1], [1]], [[1], [2]], [[0, 0, 0], [0]], [[-1, -1, 2], [2, -1]], [[1, 2, 3], [3, 2, 1]],
        [[1000000000], [1000000000]]],
 # ranges that cannot overlap: nothing ever matches, so the nested search runs to the very end every time
 gen=[{"seed": 5011, "count": 1, "args": [arr(200000, 1, 1000000000), arr(200000, -1000000000, -1)]},
      {"seed": 5012, "count": 1, "args": [arr(200000, 1, 50), arr(200000, 1, 50)]},
      {"seed": 5013, "count": 1, "args": [arr(200000, 1, 1000000000), arr(200000, 1, 1000000000)]},
      {"seed": 5014, "count": 1, "args": [arr(200000, 7, 7), arr(200000, 7, 7)]}],
 cross=[{"seed": 511, "count": 250, "args": [arrr(1, 10, -6, 6), arrr(1, 10, -6, 6)]},
        {"seed": 512, "count": 150, "args": [arrr(1, 8, 1, 4), arrr(1, 8, 1, 4)]}],
 ref="""
    public int[] commonElements(int[] a, int[] b) {
        Map<Integer, Integer> have = new HashMap<>();
        for (int x : a) have.merge(x, 1, Integer::sum);
        List<Integer> both = new ArrayList<>();
        for (int x : b) {
            Integer left = have.get(x);
            if (left != null && left > 0) {
                both.add(x);
                have.put(x, left - 1);                   // that copy is spent and cannot match again
            }
        }
        int[] out = new int[both.size()];
        for (int i = 0; i < out.length; i++) out[i] = both.get(i);
        Arrays.sort(out);
        return out;
    }""",
 brute="""
    public int[] commonElements(int[] a, int[] b) {
        boolean[] used = new boolean[a.length];
        List<Integer> both = new ArrayList<>();
        for (int x : b)                                  // hunt through the whole first list for every part
            for (int i = 0; i < a.length; i++)
                if (!used[i] && a[i] == x) {
                    used[i] = true;
                    both.add(x);
                    break;
                }
        int[] out = new int[both.size()];
        for (int i = 0; i < out.length; i++) out[i] = both.get(i);
        Arrays.sort(out);
        return out;
    }""")

prob(slug="pair-with-difference", stage=0, title="Pair With a Given Difference", difficulty="Medium",
 whats="Same map of value to first index as Pair With a Given Sum, except a value now has TWO possible partners — one d below it and one d above — so you look both up and keep the better.",
 f=fn("pairWithDiff", "int[]", ("int[]", "nums"), ("int", "d")),
 statement="""
A lab compares pairs of readings: two readings are **paired off** when they differ by exactly `d`, in either direction.

Find two positions `i < j` with `|nums[i] - nums[j]| == d` and return `[i, j]`. If several pairs work, pick the one with the **smallest `j`**; if there is still a tie, pick the **smallest `i`**. Return `[-1, -1]` if no two readings differ by `d`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9", "0 <= d <= 10^9"],
 hints=["Fix the later position j. Which values could possibly sit at i, now that the difference may fall either way?",
        "So while walking j from left to right, what should the map already hold about everything to the left?",
        "What happens to those two partner values when d is 0, and does your answer still obey the tie rule?"],
 trigger="“Find a pair differing by d” → map value → first index, then look up both x − d and x + d.",
 examples=[([[1, 5, 3], 2], [0, 2], "At index 2 the reading 3 pairs with the 1 at index 0, and nothing finishes earlier."),
           ([[4, 4], 0], [0, 1], "A difference of nothing at all, so two equal readings pair off."),
           ([[1, 2], 5], [-1, -1], "")],
 tests=[[[5], 0], [[1, 1], 0], [[1, 2], 1], [[3, 1, 3], 0], [[-1000000000, 0], 1000000000], [[2, 4, 6], 3]],
 # a difference wider than the whole range of readings: there is no pair at all, anywhere
 gen=[{"seed": 5021, "count": 1, "args": [arr(200000, 1, 1000000), K(1000000000)]},
      {"seed": 5022, "count": 1, "args": [arr(200000, 1, 1000000), K(999999999)]},
      {"seed": 5023, "count": 1, "args": [arr(200000, -1000000000, 1000000000), I(0, 1000000000)]},
      {"seed": 5024, "count": 1, "args": [arr(200000, 1, 100), K(0)]}],
 cross=[{"seed": 521, "count": 250, "args": [arrr(1, 10, -8, 8), I(0, 10)]},
        {"seed": 522, "count": 150, "args": [arrr(2, 8, -3, 3), I(0, 6)]}],
 ref="""
    public int[] pairWithDiff(int[] nums, int d) {
        Map<Long, Integer> firstAt = new HashMap<>();
        for (int j = 0; j < nums.length; j++) {
            long x = nums[j];
            Integer below = firstAt.get(x - d);           // a reading d under this one,
            Integer above = firstAt.get(x + d);           // or one d over it
            int best = -1;
            if (below != null) best = below;
            if (above != null && (best < 0 || above < best)) best = above;
            if (best >= 0) return new int[]{best, j};
            firstAt.putIfAbsent(x, j);                    // the earliest index wins the tie, so keep the first
        }
        return new int[]{-1, -1};
    }""",
 brute="""
    public int[] pairWithDiff(int[] nums, int d) {
        for (int j = 0; j < nums.length; j++)
            for (int i = 0; i < j; i++)
                if (Math.abs((long) nums[i] - nums[j]) == d) return new int[]{i, j};
        return new int[]{-1, -1};
    }""")

prob(slug="count-pairs-with-diff", stage=0, title="Count Pairs With a Given Difference", difficulty="Medium",
 whats="Count Pairs With a Given Sum again, on the difference: ask the map how many partners you have already passed — and notice that when d is 0 there is only one partner value, not two.",
 f=fn("countPairsWithDiff", "long", ("int[]", "nums"), ("int", "d")),
 statement="""
The same lab now wants the whole picture rather than one example.

Count the position pairs `i < j` with `|nums[i] - nums[j]| == d`, and return that count.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9", "0 <= d <= 10^9"],
 hints=["In Pair With a Given Difference you stopped at the first pair. What does the map have to count instead if you must not stop?",
        "For the reading at j, how many valid partners sit to its left?",
        "Write out what your method does when d is 0. Is each pair counted once, or twice?"],
 trigger="“Count pairs differing by d” → frequency map of what you passed, add count[x − d] and count[x + d].",
 examples=[([[1, 3, 5, 3], 2], 4, "1 pairs with each 3, and the 5 pairs with each 3 as well."),
           ([[7, 7, 7], 0], 3, "Any two of the three 7s differ by nothing at all."),
           ([[1, 2], 9], 0, "")],
 tests=[[[5], 0], [[1, 1], 0], [[1, 2, 3], 1], [[0, 0, 0, 0], 0], [[-1000000000, 0], 1000000000],
        [[4, 4, 4], 1]],
 gen=[{"seed": 5031, "count": 1, "args": [arr(200000, 1, 50), K(1)]},
      {"seed": 5032, "count": 1, "args": [arr(200000, -1000, 1000), I(0, 100)]},
      {"seed": 5033, "count": 1, "args": [arr(200000, 7, 7), K(0)]},
      {"seed": 5034, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(0)]}],
 cross=[{"seed": 531, "count": 250, "args": [arrr(1, 12, -5, 5), I(0, 8)]},
        {"seed": 532, "count": 150, "args": [arrr(1, 10, -2, 2), I(0, 4)]}],
 ref="""
    public long countPairsWithDiff(int[] nums, int d) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int value : nums) {
            long x = value;
            // when d is 0 both partners are x itself, and counting it twice would double every pair
            if (d == 0) pairs += count.getOrDefault(x, 0);
            else pairs += count.getOrDefault(x - d, 0) + (long) count.getOrDefault(x + d, 0);
            count.merge(x, 1, Integer::sum);
        }
        return pairs;
    }""",
 brute="""
    public long countPairsWithDiff(int[] nums, int d) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (Math.abs((long) nums[i] - nums[j]) == d) pairs++;
        return pairs;
    }""")

prob(slug="distinct-in-windows", stage=0, title="Different Values in Every Window", difficulty="Medium",
 whats="Count Equal Pairs kept a map of counts that only ever grew; this is the first one you take OUT of as well, and a key whose count falls to zero has to be deleted or the map's size stops meaning “how many different values”.",
 f=fn("distinctInWindows", "int[]", ("int[]", "nums"), ("int", "k")),
 statement="""
A radio station logs the id of each track it plays. For every stretch of `k` tracks in a row, the schedulers want to know how much variety it had.

Return an array `answer` where `answer[i]` is the number of **different** ids among `nums[i], nums[i + 1], …, nums[i + k - 1]`. The answer therefore has `nums.length - k + 1` entries.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Two windows next to each other differ by two tracks only. Which ones?",
        "A count map tells you how often each id is in the window. What do you want to read off it, and when is that reading wrong?",
        "An id whose count drops to zero is still a key in the map. Why does that matter here, when it never did before?"],
 trigger="“How many different values in every window” → a count map you add to and remove from, deleting keys that reach zero.",
 examples=[([[1, 2, 1, 3], 2], [2, 2, 2], "Each pair of neighbouring tracks happens to hold two different ids."),
           ([[1, 1, 1], 2], [1, 1], "Every window is the same track twice."),
           ([[5], 1], [1], "")],
 tests=[[[1], 1], [[1, 1], 1], [[1, 1], 2], [[1, 2, 3], 3], [[7, 7, 7, 7], 2], [[-1, 0, -1, 0, -1], 3]],
 # k about half the length: rebuilding each window from scratch costs n * k, which is far too much
 gen=[{"seed": 5041, "count": 1, "args": [arr(200000, 1, 1000000000), K(100000)]},
      {"seed": 5042, "count": 1, "args": [arr(200000, 1, 50), K(100000)]},
      {"seed": 5043, "count": 1, "args": [arr(200000, 1, 1000000000), K(200000)]},
      {"seed": 5044, "count": 1, "args": [arr(200000, 1, 5), K(99999)]}],
 # fixed lengths, so every k drawn really satisfies k <= nums.length
 cross=[{"seed": 541, "count": 200, "args": [arr(10, 1, 6), I(1, 10)]},
        {"seed": 542, "count": 150, "args": [arr(6, 1, 3), I(1, 6)]},
        {"seed": 543, "count": 60, "args": [arr(1, 1, 2), K(1)]}],
 ref="""
    public int[] distinctInWindows(int[] nums, int k) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        int[] answer = new int[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            inWindow.merge(nums[i], 1, Integer::sum);
            if (i >= k) {
                int leaving = nums[i - k];
                int left = inWindow.get(leaving) - 1;
                if (left == 0) inWindow.remove(leaving);     // a key left at zero would still be counted
                else inWindow.put(leaving, left);
            }
            if (i >= k - 1) answer[i - k + 1] = inWindow.size();
        }
        return answer;
    }""",
 brute="""
    public int[] distinctInWindows(int[] nums, int k) {
        int[] answer = new int[nums.length - k + 1];
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();             // built again from scratch for every window
            for (int i = start; i < start + k; i++) seen.add(nums[i]);
            answer[start] = seen.size();
        }
        return answer;
    }""")

# ============================== Stage 1: group by a key ==============================
prob(slug="close-words", stage=1, title="Close Enough Words", difficulty="Medium",
 whats="Same Letters is the strict case, where the two tallies match exactly; here only the SET of letters and the multiset of counts have to match, because you may also trade two letters' identities.",
 f=fn("closeWords", "boolean", ("String", "a"), ("String", "b")),
 statement="""
A cipher club counts two words as **close** when one can be turned into the other using these two moves, each as often as you like:

- swap the letters at any two positions;
- pick two letters and swap their identities everywhere at once, so that every `x` becomes a `y` and every `y` becomes an `x`.

Return `true` if `a` and `b` are close, otherwise `false`.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "a and b consist of lowercase English letters"],
 hints=["Take the two moves one at a time. What does the first move leave unchanged about a word?",
        "The second move does not introduce a letter that was not there before. So what must be true of the two sets of letters used?",
        "What does the second move do to the list of counts — change the numbers, or just which letter holds which?"],
 trigger="“Equal after swapping positions and trading letter identities” → same set of letters, same counts as a multiset.",
 examples=[(["abb", "baa"], True, "Trading the identities of a and b turns abb straight into baa."),
           (["aaab", "aabb"], False, "Both use only a and b, but one splits them three to one and the other two to two."),
           (["abc", "cba"], True, "A plain rearrangement.")],
 tests=[["a", "a"], ["a", "b"], ["ab", "ba"], ["aabb", "bbaa"], ["abc", "abd"], ["aa", "ab"]],
 gen=[{"seed": 5051, "count": 1, "args": [S(200000, "abcde"), shuffled(0, 0.5, "abcde")]},
      {"seed": 5052, "count": 1, "args": [S(200000, "ab"), shuffled(0, 0.0, "ab")]},
      {"seed": 5053, "count": 1, "args": [S(200000, WIDE), shuffled(0, 1.0, WIDE)]},
      {"seed": 5054, "count": 1, "args": [S(200000, "abc"), S(200000, "abd")]}],
 cross=[{"seed": 551, "count": 250, "args": [Sr(1, 8, "abc"), shuffled(0, 0.6, "abc")]},
        {"seed": 552, "count": 150, "args": [Sr(1, 6, "ab"), Sr(1, 6, "ab")]},
        {"seed": 553, "count": 100, "args": [Sr(1, 5, "abcd"), Sr(1, 5, "abcd")]}],
 ref="""
    public boolean closeWords(String a, String b) {
        if (a.length() != b.length()) return false;
        int[] inA = new int[26], inB = new int[26];
        for (int i = 0; i < a.length(); i++) inA[a.charAt(i) - 'a']++;
        for (int i = 0; i < b.length(); i++) inB[b.charAt(i) - 'a']++;
        for (int c = 0; c < 26; c++)
            if ((inA[c] == 0) != (inB[c] == 0)) return false;    // the same letters have to be present
        Arrays.sort(inA);
        Arrays.sort(inB);
        return Arrays.equals(inA, inB);                          // and the counts have to match as a multiset
    }""",
 brute="""
    public boolean closeWords(String a, String b) {
        if (a.length() != b.length()) return false;
        int[] inA = new int[26], inB = new int[26];
        for (int c = 0; c < 26; c++) {                           // one whole pass per letter of the alphabet
            char letter = (char) ('a' + c);
            for (int i = 0; i < a.length(); i++) if (a.charAt(i) == letter) inA[c]++;
            for (int i = 0; i < b.length(); i++) if (b.charAt(i) == letter) inB[c]++;
        }
        for (int c = 0; c < 26; c++) if ((inA[c] == 0) != (inB[c] == 0)) return false;
        for (int i = 0; i < 26; i++)                             // selection sort, both tallies at once
            for (int j = i + 1; j < 26; j++) {
                if (inA[j] < inA[i]) { int t = inA[i]; inA[i] = inA[j]; inA[j] = t; }
                if (inB[j] < inB[i]) { int t = inB[i]; inB[i] = inB[j]; inB[j] = t; }
            }
        for (int c = 0; c < 26; c++) if (inA[c] != inB[c]) return false;
        return true;
    }""")

prob(slug="shift-groups", stage=1, title="Shifted Word Groups", difficulty="Medium",
 whats="Letter Groups with a different key: not the letter tally but the gaps between neighbouring letters, which is the one thing shifting a whole word leaves alone.",
 f=fn("groupShifted", "List<List<String>>", ("String[]", "words")),
 statement="""
Shifting a word moves every one of its letters forward by the same number of places in the alphabet, with `z` wrapping round to `a` — so `"az"` shifted by one becomes `"ba"`. Two words belong together when one can be shifted into the other.

Return the groups. Each word belongs to exactly one group. List the **groups in the order their first word appears** in the input, and the **words inside each group in input order**.
""", constraints=["1 <= words.length <= 2 * 10^4", "1 <= words[i].length <= 20",
                  "words[i] consists of lowercase English letters"],
 hints=["Shifting changes every letter. Is there anything about a word it does not change?",
        "Look at two neighbouring letters before and after a shift. What happens to the distance between them?",
        "Letter Groups sorted each word to get a key. What is the matching key here, and what has to happen at the end of the alphabet?"],
 trigger="“Group words that are shifts of each other” → key on the gaps between consecutive letters, taken mod 26.",
 examples=[([["abc", "bcd", "xy", "yz", "a"]], [["abc", "bcd"], ["xy", "yz"], ["a"]],
            "abc shifts into bcd and xy shifts into yz; a has nothing to join."),
           ([["a", "b", "c"]], [["a", "b", "c"]], "Any single letter shifts into any other."),
           ([["ba", "cb"]], [["ba", "cb"]], "")],
 tests=[[["a"]], [["az", "ba"]], [["abc", "cba"]], [["aa", "bb", "cc"]], [["z", "a"]], [["ab", "ba", "ab"]]],
 # a wide alphabet puts almost every word in a group of its own, the worst case for scanning the groups
 gen=[{"seed": 5061, "count": 1, "args": [words(20000, 8, 10, "abcdefghij")]},
      {"seed": 5062, "count": 1, "args": [words(20000, 6, 6, "ab")]},
      {"seed": 5063, "count": 1, "args": [words(20000, 1, 20, "abcdefgh")]}],
 cross=[{"seed": 561, "count": 250, "args": [words_r(1, 8, 1, 4, "ab")]},
        {"seed": 562, "count": 150, "args": [words_r(1, 6, 1, 5, "abc")]}],
 ref="""
    public List<List<String>> groupShifted(String[] words) {
        // a LinkedHashMap keeps the groups in the order their first word turned up
        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (String w : words) groups.computeIfAbsent(key(w), g -> new ArrayList<>()).add(w);
        return new ArrayList<>(groups.values());
    }

    private String key(String w) {
        StringBuilder sb = new StringBuilder();
        sb.append(w.length()).append(':');
        for (int i = 1; i < w.length(); i++)                     // shifting moves both letters equally,
            sb.append((w.charAt(i) - w.charAt(i - 1) + 26) % 26).append(',');   // so the gap never moves
        return sb.toString();
    }""",
 brute="""
    public List<List<String>> groupShifted(String[] words) {
        List<List<String>> groups = new ArrayList<>();
        for (String w : words) {
            boolean placed = false;
            for (List<String> g : groups)                        // try this word against every group so far
                if (shiftOf(g.get(0), w)) {
                    g.add(w);
                    placed = true;
                    break;
                }
            if (!placed) {
                List<String> g = new ArrayList<>();
                g.add(w);
                groups.add(g);
            }
        }
        return groups;
    }

    private boolean shiftOf(String a, String b) {
        if (a.length() != b.length()) return false;
        for (int by = 0; by < 26; by++) {                        // simply try all twenty-six shifts
            boolean all = true;
            for (int i = 0; i < a.length() && all; i++)
                if ((a.charAt(i) - 'a' + by) % 26 != b.charAt(i) - 'a') all = false;
            if (all) return true;
        }
        return false;
    }""")

prob(slug="pattern-signature-count", stage=1, title="How Many Words Fit the Pattern", difficulty="Medium",
 whats="The two-way mapping of Does the Sentence Follow the Pattern? turned into a key: rewrite every word as the order in which its letters first appear, and checking a word becomes comparing two keys.",
 f=fn("countMatching", "int", ("String[]", "words"), ("String", "pattern")),
 statement="""
A word fits a pattern when the two line up letter for letter: the same pattern letter always stands for the same word letter, and two different pattern letters never stand for the same word letter. So `"abb"` fits `"mnn"`, but `"aa"` does not fit `"ab"`.

Return how many of the given `words` fit `pattern`.
""", constraints=["1 <= words.length <= 2 * 10^4", "1 <= words[i].length <= 20", "1 <= pattern.length <= 20",
                  "words and pattern consist of lowercase English letters"],
 hints=["Checking one word against the pattern is the earlier rung's job. What makes doing it once per word feel wasteful?",
        "Could you rewrite a word so that every word fitting the pattern is rewritten to exactly the same thing?",
        "Walk a word left to right. If you numbered its letters by the order you first meet them, what would “abb” become — and what would “mnn” become?"],
 trigger="“How many strings follow this pattern?” → replace each string by its first-appearance signature and compare keys.",
 examples=[([["abb", "cdd", "xyz"], "mnn"], 2, "abb and cdd both repeat their last letter, which is what mnn asks for."),
           ([["aa"], "ab"], 0, "Fitting it would make a and b stand for the same letter."),
           ([["ab", "ba"], "xy"], 2, "")],
 tests=[[["a"], "z"], [["ab"], "aa"], [["aa"], "aa"], [["abc", "aba"], "xyx"], [["abcd"], "abc"],
        [["zz", "zy"], "qq"]],
 gen=[{"seed": 5071, "count": 1, "args": [words(20000, 6, 6, "abc"), S(6, "abc")]},
      {"seed": 5072, "count": 1, "args": [words(20000, 20, 20, "abcdefghij"), S(20, "abcdefghij")]},
      {"seed": 5073, "count": 1, "args": [words(20000, 1, 20, "ab"), S(5, "ab")]}],
 cross=[{"seed": 571, "count": 250, "args": [words_r(1, 8, 1, 4, "ab"), Sr(1, 4, "ab")]},
        {"seed": 572, "count": 150, "args": [words_r(1, 6, 2, 3, "abc"), Sr(2, 3, "abc")]}],
 ref="""
    public int countMatching(String[] words, String pattern) {
        String wanted = signature(pattern);
        int matching = 0;
        for (String w : words) if (signature(w).equals(wanted)) matching++;
        return matching;
    }

    private String signature(String s) {
        Map<Character, Integer> firstAt = new HashMap<>();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            firstAt.putIfAbsent(c, firstAt.size());              // the 0th new letter, the 1st new letter, ...
            sb.append(firstAt.get(c)).append(',');
        }
        return sb.toString();
    }""",
 brute="""
    public int countMatching(String[] words, String pattern) {
        int matching = 0;
        for (String w : words) if (follows(w, pattern)) matching++;
        return matching;
    }

    private boolean follows(String w, String pattern) {
        if (w.length() != pattern.length()) return false;
        Map<Character, Character> forward = new HashMap<>(), backward = new HashMap<>();
        for (int i = 0; i < w.length(); i++) {                   // the pairing checked afresh, both ways
            char from = w.charAt(i), to = pattern.charAt(i);
            Character was = forward.putIfAbsent(from, to);
            if (was != null && was != to) return false;
            Character back = backward.putIfAbsent(to, from);
            if (back != null && back != from) return false;
        }
        return true;
    }""")

prob(slug="top-k-words", stage=1, title="Top k Words", difficulty="Medium",
 whats="Top k Most Frequent with words in place of numbers: the same count-then-order, with the tie going to the alphabetically smaller word instead of the smaller id.",
 f=fn("topKWords", "List<String>", ("String[]", "words"), ("int", "k")),
 statement="""
A help desk tags every ticket with a single word. The team wants this month's `k` most common tags.

Return the `k` words said most often, **most common first**. When two words were said equally often, the **alphabetically smaller** one comes first.
""", constraints=["1 <= words.length <= 2 * 10^4", "1 <= words[i].length <= 20",
                  "words[i] consists of lowercase English letters",
                  "1 <= k <= the number of distinct words"],
 hints=["What do you need in hand before the phrase “most common” means anything?",
        "Once you have the counts, how many things are actually left to put in order?",
        "Two words said the same number of times have to come out in a fixed order. Where does that rule belong?"],
 trigger="“Top k by frequency” → count into a map first, then order the distinct keys.",
 examples=[([["red", "blue", "red"], 1], ["red"], "red was used twice and blue once."),
           ([["a", "b"], 2], ["a", "b"], "Both once, so they come out alphabetically."),
           ([["c", "c", "a", "a", "b"], 2], ["a", "c"], "a and c were both used twice, and a is the smaller word.")],
 tests=[[["x"], 1], [["x", "x"], 1], [["b", "a"], 2], [["a", "a", "b", "b", "c"], 3], [["zz", "zz", "y"], 1],
        [["m", "n", "m", "n"], 2]],
 gen=[{"seed": 5081, "count": 1, "args": [words(20000, 1, 3, "abcde"), I(1, 100)]},
      {"seed": 5082, "count": 1, "args": [words(20000, 2, 2, "ab"), K(4)]},
      {"seed": 5083, "count": 1, "args": [words(20000, 1, 20, "abcdefgh"), K(1)]}],
 # small k against a word pool that always has that many distinct entries
 cross=[{"seed": 581, "count": 250, "args": [words_r(6, 10, 1, 2, "abcdef"), K(1)]},
        {"seed": 582, "count": 150, "args": [words_r(8, 12, 1, 2, "abcdef"), K(2)]},
        {"seed": 583, "count": 100, "args": [words_r(4, 8, 1, 1, "ab"), K(1)]}],
 ref="""
    public List<String> topKWords(String[] words, int k) {
        Map<String, Integer> count = new HashMap<>();
        for (String w : words) count.merge(w, 1, Integer::sum);
        List<String> distinct = new ArrayList<>(count.keySet());
        distinct.sort((p, q) -> {
            int byCount = Integer.compare(count.get(q), count.get(p));
            return byCount != 0 ? byCount : p.compareTo(q);       // equally common: alphabetical order
        });
        return new ArrayList<>(distinct.subList(0, Math.min(k, distinct.size())));
    }""",
 brute="""
    public List<String> topKWords(String[] words, int k) {
        List<String> distinct = new ArrayList<>();
        for (String w : words) if (!distinct.contains(w)) distinct.add(w);
        int[] freq = new int[distinct.size()];
        for (int i = 0; i < distinct.size(); i++)                 // count each tag by rereading the whole list
            for (String w : words) if (w.equals(distinct.get(i))) freq[i]++;
        List<String> top = new ArrayList<>();
        boolean[] taken = new boolean[distinct.size()];
        for (int r = 0; r < Math.min(k, distinct.size()); r++) {
            int best = -1;
            for (int i = 0; i < distinct.size(); i++) {
                if (taken[i]) continue;
                if (best < 0 || freq[i] > freq[best]
                        || (freq[i] == freq[best] && distinct.get(i).compareTo(distinct.get(best)) < 0)) best = i;
            }
            taken[best] = true;
            top.add(distinct.get(best));
        }
        return top;
    }""")

prob(slug="flip-to-equal-rows", stage=1, title="Flip Columns for Equal Rows", difficulty="Medium",
 whats="Matching Row and Column keyed a row exactly as it stands; here the key has to be normalised first, because a row and its exact opposite are settled by the very same choice of flips.",
 f=fn("maxEqualRows", "int", ("int[][]", "bits")),
 statement="""
A display is a grid of cells, each lit (`1`) or dark (`0`). You may pick any set of columns and flip every cell in them, turning lit into dark and dark into lit. A row is **plain** when, after the flipping, all of its cells read the same — all `0`s or all `1`s.

Pick the set of columns that leaves as many plain rows as possible, and return how many rows that is.
""", constraints=["1 <= rows, cols", "rows * cols <= 2 * 10^5", "bits[r][c] is 0 or 1"],
 hints=["Start with one row. Is there always a choice of columns that makes that row plain?",
        "Now take a second row. Under what circumstances does the choice that settles the first row settle the second one too?",
        "So which rows can be grouped together, and what key would put exactly those rows in one bucket?"],
 trigger="“Flip columns to make rows equal” → normalise each row so it starts with 0, then count the keys.",
 examples=[([[[0, 1], [1, 0]]], 2, "Flipping the second column leaves 00 and 11, and both of those are plain."),
           ([[[0, 0], [0, 1]]], 1, "No choice of columns makes both rows plain at once."),
           ([[[1, 1, 1], [0, 0, 0]]], 2, "The rows are exact opposites, so one choice settles them both.")],
 tests=[[[[0]]], [[[0], [1]]], [[[1, 0], [1, 0], [0, 1]]], [[[0, 0], [0, 0]]],
        [[[0, 1, 0], [1, 0, 1], [0, 0, 0]]], [[[1]]]],
 gen=[{"seed": 5091, "count": 1, "args": [grid(20000, 10, 0, 1)]},
      {"seed": 5092, "count": 1, "args": [grid(200000, 1, 0, 1)]},
      {"seed": 5093, "count": 1, "args": [grid(2000, 100, 0, 1)]},
      {"seed": 5094, "count": 1, "args": [grid(20000, 10, 0, 0)]}],
 cross=[{"seed": 591, "count": 250, "args": [grid(4, 3, 0, 1)]},
        {"seed": 592, "count": 150, "args": [grid(6, 2, 0, 1)]},
        {"seed": 593, "count": 100, "args": [grid(3, 5, 0, 1)]}],
 ref="""
    public int maxEqualRows(int[][] bits) {
        Map<String, Integer> shapes = new HashMap<>();
        int best = 0;
        for (int[] row : bits) {
            int flip = row[0];                                   // read every row as though it began with 0,
            StringBuilder sb = new StringBuilder(row.length);    // so a row and its opposite share a key
            for (int bit : row) sb.append(bit ^ flip);
            best = Math.max(best, shapes.merge(sb.toString(), 1, Integer::sum));
        }
        return best;
    }""",
 brute="""
    public int maxEqualRows(int[][] bits) {
        int best = 0;
        for (int[] row : bits) {
            int together = 0;
            for (int[] other : bits) {                           // compare this row against every other row
                boolean same = true, opposite = true;
                for (int c = 0; c < row.length; c++) {
                    if (row[c] != other[c]) same = false;
                    else opposite = false;
                }
                if (same || opposite) together++;
            }
            best = Math.max(best, together);
        }
        return best;
    }""")

# ============================== Stage 2: the array is the hash table ==============================
prob(slug="missing-and-repeated", stage=2, title="The Double and the Gap", difficulty="Easy",
 whats="Missing Numbers and Repeated Numbers answered in one pass: the very same sign marks name both the value that came twice and the one that never came.",
 f=fn("missingAndRepeated", "int[]", ("int[]", "nums")),
 statement="""
The cloakroom again: `n` numbered pegs, `n` tickets, each ticket showing a number from `1` to `n`. This time exactly one number was written on two tickets, and exactly one number was never written at all.

Return `[repeated, missing]`: the number that appears twice, then the number that does not appear. Use only a constant amount of extra memory beyond the array you were given.
""", constraints=["2 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= nums.length",
                  "exactly one value appears twice and exactly one value does not appear"],
 hints=["Missing Numbers marked slot v − 1 to record that value v turned up. What did Repeated Numbers read off those same marks?",
        "Can one walk of the array collect both facts at once?",
        "After the marking pass, what is still true of the slot belonging to the number nobody wrote?"],
 trigger="“One value twice, one value missing, in 1..n” → sign-mark slot v − 1; a marked slot names the double, an unmarked one the gap.",
 examples=[([[1, 2, 2, 4]], [2, 3], "2 was written on two tickets, and 3 on none."),
           ([[2, 1, 1]], [1, 3], ""),
           ([[2, 2]], [2, 1], "")],
 tests=[[[1, 1]], [[2, 2]], [[1, 2, 3, 3]], [[3, 3, 2, 1]], [[1, 1, 2, 3]], [[4, 3, 2, 2]]],
 gen=[{"seed": 5101, "count": 2, "args": [one_twice(200000)]},
      {"seed": 5102, "count": 1, "args": [one_twice(200000)]},
      {"seed": 5103, "count": 1, "args": [one_twice(199999)]}],
 cross=[{"seed": 601, "count": 250, "args": [one_twice_r(2, 10)]},
        {"seed": 602, "count": 150, "args": [one_twice_r(2, 5)]}],
 ref="""
    public int[] missingAndRepeated(int[] nums) {
        int repeated = -1;
        for (int x : nums) {
            int slot = Math.abs(x) - 1;
            if (nums[slot] < 0) repeated = Math.abs(x);          // this slot was marked already
            else nums[slot] = -nums[slot];
        }
        int missing = -1;
        for (int i = 0; i < nums.length; i++) if (nums[i] > 0) missing = i + 1;
        return new int[]{repeated, missing};
    }""",
 brute="""
    public int[] missingAndRepeated(int[] nums) {
        int[] times = new int[nums.length + 1];                  // a second array, which the rung rules out
        for (int x : nums) times[x]++;
        int repeated = -1, missing = -1;
        for (int v = 1; v <= nums.length; v++) {
            if (times[v] == 2) repeated = v;
            if (times[v] == 0) missing = v;
        }
        return new int[]{repeated, missing};
    }""")

prob(slug="first-missing-in-range", stage=2, title="First Gap in 1..n", difficulty="Medium",
 whats="The step before Smallest Missing Positive: here every value really is between 1 and n, so the sign marks of Missing Numbers are enough and nothing has to be swapped into place.",
 f=fn("firstMissing1toN", "int", ("int[]", "nums")),
 statement="""
A depot of `n` lockers, numbered `1` to `n`, keeps a log of which locker each delivery went into. Every entry in the log is a real locker number, but a locker may appear many times, and some may never appear.

Return the smallest locker number from `1` to `n + 1` that is **not** in the log. Use only a constant amount of extra memory beyond the array you were given.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= nums.length",
                  "only a constant amount of extra memory may be used"],
 hints=["Which earlier rung already finds every missing value when the values are promised to lie in 1..n?",
        "You only want the first gap, not all of them. Does that change the marking pass, or only what you do afterwards?",
        "If the log turns out to mention every locker, what should come back?"],
 trigger="Values promised to be 1..n and you want the first gap → sign-mark slot v − 1, then find the first slot still positive.",
 examples=[([[1, 2, 2]], 3, "Lockers 1 and 2 were used; 3 was not."),
           ([[1, 2, 3]], 4, "Every locker was used, so the answer runs past the end."),
           ([[2, 2]], 1, "")],
 tests=[[[1]], [[1, 1]], [[2, 1]], [[2, 2]], [[1, 2, 3, 4]], [[3, 3, 3]]],
 gen=[{"seed": 5111, "count": 2, "args": [upto_n(200000)]},
      {"seed": 5112, "count": 1, "args": [upto_n(200000, -199999)]},
      {"seed": 5113, "count": 1, "args": [upto_n(200000, -100000)]}],
 cross=[{"seed": 611, "count": 250, "args": [upto_n_r(1, 10)]},
        {"seed": 612, "count": 150, "args": [upto_n_r(1, 4)]}],
 ref="""
    public int firstMissing1toN(int[] nums) {
        for (int x : nums) {
            int slot = Math.abs(x) - 1;                          // every value is in range, so this is safe
            if (nums[slot] > 0) nums[slot] = -nums[slot];
        }
        for (int i = 0; i < nums.length; i++) if (nums[i] > 0) return i + 1;
        return nums.length + 1;
    }""",
 brute="""
    public int firstMissing1toN(int[] nums) {
        boolean[] used = new boolean[nums.length + 2];           // a second array, which the rung rules out
        for (int x : nums) used[x] = true;
        for (int v = 1; ; v++) if (!used[v]) return v;
    }""")

prob(slug="longest-with-diff", stage=2, title="Longest Chain With a Fixed Step", difficulty="Medium",
 whats="Longest Run of Consecutive Values asked a set “is x − 1 here?”; this asks a map “how long was the best chain ending at x − d?”, so the map now stores a length rather than mere membership.",
 f=fn("longestWithDiff", "int", ("int[]", "nums"), ("int", "d")),
 statement="""
A climber records the altitude of each hold, in the order they come up the wall. A **chain** is any selection of holds, kept in the order they were recorded, in which each hold after the first is exactly `d` higher than the one before it. A step `d` may be negative, or zero.

Return the length of the longest chain.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9", "-10^9 <= d <= 10^9"],
 hints=["Think about the hold where a chain ends. What single earlier value could the hold before it have had?",
        "Suppose you already knew, for every altitude, the longest chain ending there. How would you extend that to the hold you are looking at now?",
        "What should the map hold at the end, and what does a step of zero do to your reasoning?"],
 trigger="“Longest run with a fixed step, keeping order” → map value → best chain ending there, built left to right.",
 examples=[([[1, 5, 3, 7], 2], 2, "1 then 3 is a chain of two, and so is 5 then 7; nothing longer exists."),
           ([[4, 4, 4], 0], 3, "With a step of zero every repeat carries the chain on."),
           ([[7], 5], 1, "")],
 tests=[[[1], 0], [[1, 1], 0], [[5, 4, 3, 2, 1], -1], [[1, 2, 3], 5], [[0, 0, 0, 0], 0],
        [[-1000000000, 0], 1000000000]],
 gen=[{"seed": 5121, "count": 1, "args": [arr(200000, 1, 200000), K(1)]},
      {"seed": 5122, "count": 1, "args": [arr(200000, -1000000000, 1000000000), I(-1000000000, 1000000000)]},
      {"seed": 5123, "count": 1, "args": [arr(200000, 5, 5), K(0)]},
      {"seed": 5124, "count": 1, "args": [arr(200000, 1, 1000), K(-1)]}],
 cross=[{"seed": 621, "count": 250, "args": [arrr(1, 10, 1, 8), I(-3, 3)]},
        {"seed": 622, "count": 150, "args": [arrr(1, 12, -3, 3), I(-2, 2)]}],
 ref="""
    public int longestWithDiff(int[] nums, int d) {
        Map<Long, Integer> best = new HashMap<>();
        int longest = 0;
        for (int value : nums) {
            long x = value;
            int here = best.getOrDefault(x - d, 0) + 1;          // carry on from whatever ended at x - d
            best.put(x, here);
            longest = Math.max(longest, here);
        }
        return longest;
    }""",
 brute="""
    public int longestWithDiff(int[] nums, int d) {
        int n = nums.length, longest = 0;
        int[] ending = new int[n];
        for (int j = 0; j < n; j++) {
            ending[j] = 1;
            for (int i = 0; i < j; i++)                          // look back over every earlier hold
                if ((long) nums[i] + d == nums[j]) ending[j] = Math.max(ending[j], ending[i] + 1);
            longest = Math.max(longest, ending[j]);
        }
        return longest;
    }""")

# ============================== Stage 3: transform, then count pairs ==============================
prob(slug="mirror-pairs", stage=3, title="Mirror Pairs", difficulty="Medium",
 whats="Steady Pairs with the sign turned round: nums[i] − nums[j] == j − i rearranges to nums[i] + i == nums[j] + j, so the key is a sum where it used to be a difference.",
 f=fn("countMirrorPairs", "long", ("int[]", "nums")),
 statement="""
A gauge reports one reading per second: `nums[i]` is the reading at second `i`. A pair of seconds `i < j` is **mirrored** if the reading fell by exactly one per second in between, that is `nums[i] - nums[j] == j - i`.

Return the number of mirrored pairs.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["The condition names both seconds at once. Can you shuffle it so that each side mentions only one of them?",
        "Steady Pairs ended with a subtraction as its key. What does this one end with?",
        "Once both sides read the same way, which earlier rung is this?"],
 trigger="A condition tying i to j → rewrite it as f(i) = f(j), then count equal keys.",
 examples=[([[5, 4, 3, 9]], 3, "The first three readings fall by exactly one per second, which gives three pairs."),
           ([[7, 7]], 0, ""),
           ([[3, 1, 1, -1]], 2, "Seconds 0 and 2, and seconds 1 and 3.")],
 tests=[[[5]], [[1, 0, -1]], [[0, 0, 0]], [[1000000000, 999999999]], [[2, 2, 2, 2]], [[10, 9, 8, 7, 6]]],
 gen=[{"seed": 5131, "count": 1, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 5132, "count": 1, "args": [arr(200000, 1, 100)]},
      {"seed": 5133, "count": 1, "args": [arr(200000, 1, 200000)]},
      {"seed": 5134, "count": 1, "args": [arr(200000, 5, 5)]}],
 cross=[{"seed": 631, "count": 250, "args": [arrr(1, 10, -3, 3)]},
        {"seed": 632, "count": 150, "args": [arrr(1, 12, 1, 4)]}],
 ref="""
    public long countMirrorPairs(int[] nums) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            long key = (long) nums[i] + i;                       // nums[i] + i == nums[j] + j
            int seen = count.getOrDefault(key, 0);
            pairs += seen;
            count.put(key, seen + 1);
        }
        return pairs;
    }""",
 brute="""
    public long countMirrorPairs(int[] nums) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if ((long) nums[i] - nums[j] == j - i) pairs++;
        return pairs;
    }""")

prob(slug="digit-anagram-pairs", stage=3, title="Tickets With the Same Digits", difficulty="Medium",
 whats="Best Pair With Equal Digit Sums keyed on the digit SUM; the digit TALLY is a sharper key, and this time you count every pair rather than keeping the best one.",
 f=fn("countDigitAnagramPairs", "long", ("int[]", "nums")),
 statement="""
A raffle prints a whole number on each ticket. Two tickets are **cousins** when one ticket's digits can be rearranged into the other's — `12` and `21` are cousins, while `10` and `100` are not, because they do not even use the same number of digits.

Return the number of index pairs `i < j` whose tickets are cousins.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9"],
 hints=["Two cousins need not be equal, but something built from them must be. What?",
        "Best Pair With Equal Digit Sums boiled a number down to one number. Why is a digit sum too blunt here — which non-cousins would it lump together?",
        "Once every ticket has a key, which earlier rung does the counting?"],
 trigger="“Pairs whose digits are rearrangements” → key on the digit tally (or the sorted digits), then count equal keys.",
 examples=[([[12, 21, 34]], 1, "12 and 21 are built from the same two digits."),
           ([[1, 10, 100]], 0, "One digit, two digits and three digits."),
           ([[5, 5, 5]], 3, "Any two of the three.")],
 tests=[[[0]], [[0, 0]], [[1, 1, 1, 1]], [[10, 1]], [[1000000000, 1000000000]], [[123, 321, 213, 99]]],
 gen=[{"seed": 5141, "count": 1, "args": [arr(200000, 1, 1000000000)]},
      {"seed": 5142, "count": 1, "args": [arr(200000, 1, 1000)]},
      {"seed": 5143, "count": 1, "args": [arr(200000, 0, 0)]},
      {"seed": 5144, "count": 1, "args": [arr(200000, 100, 999)]}],
 cross=[{"seed": 641, "count": 250, "args": [arrr(1, 10, 0, 100)]},
        {"seed": 642, "count": 150, "args": [arrr(1, 8, 1, 1000)]}],
 ref="""
    public long countDigitAnagramPairs(int[] nums) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int x : nums) {
            long key = 0;
            int t = x;
            do {
                // four bits per digit: a ten-digit number can hold a digit at most ten times, and ten fits
                key += 1L << (4 * (t % 10));
                t /= 10;
            } while (t > 0);
            int seen = count.getOrDefault(key, 0);
            pairs += seen;
            count.put(key, seen + 1);
        }
        return pairs;
    }""",
 brute="""
    public long countDigitAnagramPairs(int[] nums) {
        String[] digits = new String[nums.length];
        for (int i = 0; i < nums.length; i++) {
            char[] cs = String.valueOf(nums[i]).toCharArray();
            Arrays.sort(cs);
            digits[i] = new String(cs);
        }
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (digits[i].equals(digits[j])) pairs++;
        return pairs;
    }""")

prob(slug="same-shape-rectangles", stage=3, title="Rectangles of the Same Shape", difficulty="Medium",
 whats="A computed key as in Best Pair With Equal Digit Sums, except this one must be REDUCED before it can be hashed: divide both sides by their greatest common divisor, because 2 by 3 and 4 by 6 are the same shape.",
 f=fn("sameShapePairs", "long", ("int[][]", "rects")),
 statement="""
A framing shop lists each frame it stocks as `[width, height]`. Two frames are the **same shape** when their widths and heights are in the same proportion — a 2 by 3 frame and a 4 by 6 frame are the same shape, just different sizes.

Return the number of index pairs `i < j` whose frames are the same shape.
""", constraints=["1 <= rects.length <= 2 * 10^5", "rects[i].length == 2",
                  "1 <= rects[i][0], rects[i][1] <= 10^9",
                  "the proportion must be compared exactly; a floating point ratio is not accurate enough here"],
 hints=["Two frames are the same shape when one proportion equals another. How do you compare two proportions without ever dividing?",
        "You want a key, though, not a comparison. What is the smallest frame of each shape?",
        "Which number, divided out of both sides, gets you there?"],
 trigger="“Group things by a ratio” → divide both parts by their gcd and key on the reduced pair, never on a double.",
 examples=[([[[2, 3], [4, 6], [1, 2]]], 1, "2 by 3 and 4 by 6 are the same shape; 1 by 2 matches neither."),
           ([[[1, 1], [5, 5], [9, 9]]], 3, "All three are squares."),
           ([[[1, 2], [2, 1]]], 0, "")],
 tests=[[[[1, 1]]], [[[1, 1], [1, 1]]], [[[1000000000, 1], [1000000000, 1]]], [[[2, 4], [3, 6], [5, 10]]],
        [[[1, 3], [2, 6], [3, 9], [4, 12]]], [[[7, 5], [5, 7]]]],
 gen=[{"seed": 5151, "count": 1, "args": [grid(200000, 2, 1, 1000000000)]},
      {"seed": 5152, "count": 1, "args": [grid(200000, 2, 1, 100)]},
      {"seed": 5153, "count": 1, "args": [grid(200000, 2, 1, 1)]},
      {"seed": 5154, "count": 1, "args": [grid(200000, 2, 1, 10)]}],
 cross=[{"seed": 651, "count": 250, "args": [grid(8, 2, 1, 12)]},
        {"seed": 652, "count": 150, "args": [grid(5, 2, 1, 4)]}],
 ref="""
    public long sameShapePairs(int[][] rects) {
        Map<Long, Integer> shapes = new HashMap<>();
        long pairs = 0;
        for (int[] rect : rects) {
            int g = gcd(rect[0], rect[1]);                       // the smallest frame of this shape
            long key = ((long) (rect[0] / g) << 32) | (rect[1] / g);
            int seen = shapes.getOrDefault(key, 0);
            pairs += seen;
            shapes.put(key, seen + 1);
        }
        return pairs;
    }

    private int gcd(int a, int b) {
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return a;
    }""",
 brute="""
    public long sameShapePairs(int[][] rects) {
        long pairs = 0;
        for (int i = 0; i < rects.length; i++)
            for (int j = i + 1; j < rects.length; j++)
                // w1 / h1 == w2 / h2, cross-multiplied so nothing is ever divided
                if ((long) rects[i][0] * rects[j][1] == (long) rects[j][0] * rects[i][1]) pairs++;
        return pairs;
    }""")

prob(slug="cross-list-pairs", stage=3, title="One From Each of Two Lists", difficulty="Easy",
 whats="Count Pairs With a Given Sum split over two lists, and the step before One From Each of Four Lists: hash one list and scan the other. Four lists is this same move, once each half has been folded down into its sums.",
 f=fn("countCrossPairs", "long", ("int[]", "a"), ("int[]", "b"), ("int", "target")),
 statement="""
Two suppliers each send a price list. A bundle is **on budget** when one item is taken from each list and the two prices add up to exactly `target`.

Count the pairs `(i, j)` with `a[i] + b[j] == target`. Two pairs are different when any index differs, even if the prices are the same.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "-10^9 <= a[i], b[j] <= 10^9", "-10^9 <= target <= 10^9"],
 hints=["Trying every bundle means one loop per list. How many steps is that when both lists are long?",
        "Fix the price you take from the second list. What is the only price that would complete the bundle?",
        "Which earlier rung already answers “how many of this exact value have I got?” in one step?"],
 trigger="“One from each of two lists summing to T” → tally one list, then look up target − y for each y in the other.",
 examples=[([[1, 2], [3, 2], 4], 2, "1 with 3, and 2 with 2."),
           ([[0], [0], 0], 1, ""),
           ([[1, 1], [1, 1], 2], 4, "Each of the two 1s on the left pairs with each of the two on the right.")],
 tests=[[[1], [1], 2], [[1], [1], 3], [[0, 0], [0, 0], 0], [[-1000000000], [1000000000], 0],
        [[5, 5, 5], [5], 10], [[1, 2, 3], [4, 5, 6], 7]],
 # a target no bundle can reach: the nested loop has to try every single pair
 gen=[{"seed": 5161, "count": 1, "args": [arr(200000, 1, 1000000000), arr(200000, 1, 1000000000), K(-5)]},
      {"seed": 5162, "count": 1, "args": [arr(200000, 1, 50), arr(200000, 1, 50), K(51)]},
      {"seed": 5163, "count": 1, "args": [arr(200000, -1000, 1000), arr(200000, -1000, 1000), K(0)]},
      {"seed": 5164, "count": 1, "args": [arr(200000, 7, 7), arr(200000, 7, 7), K(14)]}],
 cross=[{"seed": 661, "count": 250, "args": [arrr(1, 10, -5, 5), arrr(1, 10, -5, 5), I(-8, 8)]},
        {"seed": 662, "count": 150, "args": [arrr(1, 8, -2, 2), arrr(1, 8, -2, 2), I(-3, 3)]}],
 ref="""
    public long countCrossPairs(int[] a, int[] b, int target) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int x : a) count.merge(x, 1, Integer::sum);
        long pairs = 0;
        for (int y : b) {
            long wanted = (long) target - y;                     // may fall outside int, and then nothing matches
            if (wanted >= Integer.MIN_VALUE && wanted <= Integer.MAX_VALUE)
                pairs += count.getOrDefault((int) wanted, 0);
        }
        return pairs;
    }""",
 brute="""
    public long countCrossPairs(int[] a, int[] b, int target) {
        long pairs = 0;
        for (int x : a)
            for (int y : b)
                if ((long) x + y == target) pairs++;
        return pairs;
    }""")

# ============================== Stage 4: arrays in place ==============================
prob(slug="water-level", stage=4, title="Water Level", difficulty="Medium",
 whats="Product of Everything Else's two sweeps with max in place of product: the tallest bar at or left of i, against the tallest at or right of it.",
 f=fn("waterLevel", "int[]", ("int[]", "heights")),
 statement="""
A row of bars of different heights stands in a tank, and the tank is filled until water pours over the ends. Above each position the water settles at whichever is **lower**: the tallest bar at or to the left of that position, or the tallest bar at or to its right.

Return an array `level` where `level[i]` is that height above position `i`.
""", constraints=["1 <= heights.length <= 2 * 10^5", "0 <= heights[i] <= 10^9"],
 hints=["The answer at position i is built from two facts, one looking left and one looking right. What are they?",
        "Can you work out all the left-hand facts in a single pass? In which direction?",
        "Do you need a second array for the right-hand facts, or can the answer array carry them?"],
 trigger="“Something about everything left of me and everything right of me” → one forward sweep and one backward sweep.",
 examples=[([[3, 1, 2]], [3, 2, 2], "Over the dip the surface is held down by the 2 to its right."),
           ([[1, 2, 3]], [1, 2, 3], "Each bar is the tallest at or to the left of itself."),
           ([[5]], [5], "")],
 tests=[[[0]], [[0, 0]], [[1, 0, 1]], [[1000000000, 0, 1000000000]], [[5, 4, 3, 2, 1]], [[2, 2, 2]]],
 gen=[{"seed": 5171, "count": 1, "args": [arr(200000, 0, 1000000000)]},
      {"seed": 5172, "count": 1, "args": [arr(200000, 0, 0)]},
      {"seed": 5173, "count": 1, "args": [arr(200000, 1, 10)]},
      {"seed": 5174, "count": 1, "args": [arr(200000, 0, 1)]}],
 cross=[{"seed": 671, "count": 250, "args": [arrr(1, 10, 0, 9)]},
        {"seed": 672, "count": 150, "args": [arrr(1, 12, 0, 3)]}],
 ref="""
    public int[] waterLevel(int[] heights) {
        int n = heights.length;
        int[] level = new int[n];
        int tallest = 0;
        for (int i = 0; i < n; i++) {                            // the tallest bar at or left of i
            tallest = Math.max(tallest, heights[i]);
            level[i] = tallest;
        }
        tallest = 0;
        for (int i = n - 1; i >= 0; i--) {                       // against the tallest at or right of i
            tallest = Math.max(tallest, heights[i]);
            level[i] = Math.min(level[i], tallest);
        }
        return level;
    }""",
 brute="""
    public int[] waterLevel(int[] heights) {
        int n = heights.length;
        int[] level = new int[n];
        for (int i = 0; i < n; i++) {                            // both sides scanned again for every position
            int left = 0, right = 0;
            for (int j = 0; j <= i; j++) left = Math.max(left, heights[j]);
            for (int j = i; j < n; j++) right = Math.max(right, heights[j]);
            level[i] = Math.min(left, right);
        }
        return level;
    }""")

prob(slug="majority-or-none", stage=4, title="Majority, or None at All", difficulty="Easy",
 whats="Majority Vote without the promise: the vote still finds the only candidate that could possibly win, so all that is missing is a second pass to check it really did.",
 f=fn("majorityOrNone", "int", ("int[]", "nums")),
 statement="""
A committee votes by shouting out candidate ids, one after another. This time nobody has promised that any candidate won **strictly more than half** of the votes.

Return the id of the candidate who did, or `-1` if no candidate did. Candidate ids are always positive, so `-1` can never be mistaken for one. Try to do it with a couple of variables — no map, no sorting.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9"],
 hints=["Run the pairing-off argument of the earlier rung on a list with no winner. What does it leave you holding?",
        "Whatever it leaves you holding, what is the one thing you still do not know about it?",
        "How many extra passes does finding that out cost?"],
 trigger="“A value occurring more than half the time, if there is one” → the voting pass, then a counting pass to confirm.",
 examples=[([[3, 3, 1]], 3, "3 took two of the three votes."),
           ([[1, 2]], -1, "Neither candidate has more than half."),
           ([[4]], 4, "")],
 tests=[[[1, 1, 2, 2]], [[1, 1, 1, 2, 2]], [[7]], [[1000000000, 1000000000, 5]], [[1, 2, 3]],
        [[9, 9, 9, 9, 1, 2]]],
 gen=[{"seed": 5181, "count": 1, "args": [choice(200000, [7, 7, 7, 7, 1, 2, 3])]},
      {"seed": 5182, "count": 1, "args": [arr(200000, 1, 1000000000)]},
      {"seed": 5183, "count": 1, "args": [choice(200000, [1, 2])]},
      {"seed": 5184, "count": 1, "args": [choice(200000, [5, 5, 5, 5, 5, 1, 2, 3, 4])]}],
 cross=[{"seed": 681, "count": 250, "args": [choice_r(1, 15, [3, 3, 3, 1, 2])]},
        {"seed": 682, "count": 150, "args": [choice_r(1, 12, [1, 2])]},
        {"seed": 683, "count": 100, "args": [choice_r(1, 9, [4, 4, 4, 4, 1, 2, 3])]}],
 ref="""
    public int majorityOrNone(int[] nums) {
        int candidate = nums[0], votes = 0;
        for (int x : nums) {                                     // the vote narrows it to one possibility
            if (votes == 0) candidate = x;
            votes += x == candidate ? 1 : -1;
        }
        int times = 0;
        for (int x : nums) if (x == candidate) times++;          // and now check that possibility really won
        return (long) times * 2 > nums.length ? candidate : -1;
    }""",
 brute="""
    public int majorityOrNone(int[] nums) {
        Map<Integer, Integer> votes = new HashMap<>();           // the map the rung is trying to do without
        for (int x : nums) votes.merge(x, 1, Integer::sum);
        for (Map.Entry<Integer, Integer> e : votes.entrySet())
            if ((long) e.getValue() * 2 > nums.length) return e.getKey();
        return -1;
    }""")

prob(slug="reverse-words", stage=4, title="Reverse the Words", difficulty="Medium",
 whats="Rotate Right's three reversals once more, on words instead of blocks: reverse the whole line, then reverse each word back into shape.",
 f=fn("reverseWords", "void", ("char[]", "s"), out=0),
 statement="""
A scrolling sign holds one line of text as an array of characters: lowercase words separated by single spaces, with no space at either end.

Reverse the **order of the words**, leaving each word itself spelled the right way round, and do it **inside the array you were given**. Your method returns nothing; the array is the answer. Do not build a second array of the same size.
""", constraints=["1 <= s.length <= 2 * 10^5",
                  "s holds lowercase English letters and single spaces",
                  "s has no leading or trailing space, and never two spaces in a row"],
 hints=["Reverse the whole line and read it. How close is that to what you want, and what exactly is wrong with it?",
        "Which earlier rung fixed a very similar “right blocks, wrong insides” problem?",
        "How do you find where each word starts and stops on a second pass?"],
 trigger="“Reverse the words, in place” → reverse everything, then reverse each word back.",
 examples=[(["the sky"], list("sky the"), "The two words trade places, but sky is still spelled sky."),
           (["one"], list("one"), ""),
           (["a b c"], list("c b a"), "")],
 tests=[["a"], ["a b"], ["ab cd"], ["x y z"], ["hello world"], ["aa bb cc dd"]],
 gen=[{"seed": 5191, "count": 1, "args": [line(200000, 1, 10)]},
      {"seed": 5192, "count": 1, "args": [line(200000, 1, 1)]},
      {"seed": 5193, "count": 1, "args": [line(200000, 20, 20)]},
      {"seed": 5194, "count": 1, "args": [line(199999, 3, 7)]}],
 cross=[{"seed": 691, "count": 250, "args": [line_r(1, 12, 1, 3, "abc")]},
        {"seed": 692, "count": 150, "args": [line_r(1, 8, 1, 2, "ab")]}],
 ref="""
    public void reverseWords(char[] s) {
        reverse(s, 0, s.length - 1);                             // the whole line, so the last word leads
        int start = 0;
        for (int i = 0; i <= s.length; i++)
            if (i == s.length || s[i] == ' ') {                  // then each word back the right way round
                reverse(s, start, i - 1);
                start = i + 1;
            }
    }

    private void reverse(char[] s, int from, int to) {
        while (from < to) {
            char t = s[from];
            s[from++] = s[to];
            s[to--] = t;
        }
    }""",
 brute="""
    public void reverseWords(char[] s) {
        String[] words = new String(s).split(" ");               // a whole second copy of the line
        StringBuilder sb = new StringBuilder(s.length);
        for (int i = words.length - 1; i >= 0; i--) {
            sb.append(words[i]);
            if (i > 0) sb.append(' ');
        }
        for (int i = 0; i < s.length; i++) s[i] = sb.charAt(i);
    }""")

prob(slug="spiral-fill", stage=4, title="Fill in a Spiral", difficulty="Medium",
 whats="Spiral Walk run backwards: the very same four boundaries, except you write 1, 2, 3, … into the grid instead of reading values out of it.",
 f=fn("spiralFill", "int[][]", ("int", "rows"), ("int", "cols")),
 statement="""
A warehouse numbers the bays of an empty `rows` by `cols` floor by walking it in a spiral: right along the top row, down the last column, left along the bottom row, up the first column, then inwards and round again.

Return the finished grid, with the bays numbered `1` to `rows * cols` in the order they are walked.
""", constraints=["1 <= rows, cols", "rows * cols <= 4 * 10^5"],
 hints=["Spiral Walk read a grid ring by ring. What state did it keep, and does writing need anything more?",
        "After the top row has been numbered, which rows are still waiting?",
        "A single leftover row or column is the case that trips people up — what stops you numbering it twice?"],
 trigger="“Fill a grid in spiral order” → keep top/bottom/left/right and move them inwards as you write.",
 examples=[([2, 3], [[1, 2, 3], [6, 5, 4]], "Right along the top row, then back along the bottom one."),
           ([1, 1], [[1]], ""),
           ([3, 1], [[1], [2], [3]], "")],
 tests=[[1, 4], [4, 1], [2, 2], [3, 3], [2, 4], [5, 2]],
 gen=[{"seed": 5201, "count": 1, "args": [K(600), K(600)]},
      {"seed": 5202, "count": 1, "args": [K(1), K(400000)]},
      {"seed": 5203, "count": 1, "args": [K(400000), K(1)]},
      {"seed": 5204, "count": 1, "args": [K(400), K(1000)]},
      {"seed": 5205, "count": 1, "args": [K(2), K(200000)]}],
 cross=[{"seed": 701, "count": 250, "args": [I(1, 8), I(1, 8)]},
        {"seed": 702, "count": 150, "args": [I(1, 5), I(1, 5)]},
        {"seed": 703, "count": 100, "args": [I(1, 3), I(1, 3)]}],
 ref="""
    public int[][] spiralFill(int rows, int cols) {
        int[][] grid = new int[rows][cols];
        int top = 0, bottom = rows - 1, left = 0, right = cols - 1, next = 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) grid[top][c] = next++;
            top++;
            for (int r = top; r <= bottom; r++) grid[r][right] = next++;
            right--;
            if (top <= bottom) {                                 // only if a bottom row is still left over
                for (int c = right; c >= left; c--) grid[bottom][c] = next++;
                bottom--;
            }
            if (left <= right) {                                 // and only if a first column is
                for (int r = bottom; r >= top; r--) grid[r][left] = next++;
                left++;
            }
        }
        return grid;
    }""",
 brute="""
    public int[][] spiralFill(int rows, int cols) {
        int[][] grid = new int[rows][cols];
        boolean[][] filled = new boolean[rows][cols];            // a whole second grid to remember where it has been
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};
        int r = 0, c = 0, facing = 0;
        for (int next = 1; next <= rows * cols; next++) {
            grid[r][c] = next;
            filled[r][c] = true;
            int nr = r + dr[facing], nc = c + dc[facing];
            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || filled[nr][nc]) {
                facing = (facing + 1) % 4;                        // turn when the way ahead is blocked
                nr = r + dr[facing];
                nc = c + dc[facing];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }""")

prob(slug="diagonal-zigzag", stage=4, title="Zigzag Along the Diagonals", difficulty="Medium",
 whats="Spiral Walk crossed a grid by shrinking four boundaries; this groups its cells instead — every cell on one anti-diagonal shares the same r + c, and the direction of travel flips from one diagonal to the next.",
 f=fn("diagonalZigzag", "int[]", ("int[][]", "grid")),
 statement="""
A scanner reads a grid along its anti-diagonals, alternating direction. It starts at the top-left cell and travels **up and to the right**; on the next diagonal it travels **down and to the left**; and so on, turning on every diagonal.

Return the grid's values in the order the scanner reads them.
""", constraints=["1 <= rows, cols", "rows * cols <= 4 * 10^5", "-10^9 <= grid[r][c] <= 10^9"],
 hints=["Write out the row and column of a few cells on the same diagonal. What do they have in common?",
        "For one diagonal, where does it start and where does it stop — and how does that change once the diagonal runs off an edge?",
        "Which diagonals are read upwards and which downwards?"],
 trigger="“Read a grid diagonally” → group cells by r + c, and reverse every other group.",
 examples=[([[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [1, 2, 4, 7, 5, 3, 6, 8, 9],
            "The single corner, then 2 and 4 downwards, then 7, 5, 3 upwards, and so on."),
           ([[[1, 2]]], [1, 2], ""),
           ([[[1], [2]]], [1, 2], "")],
 tests=[[[[5]]], [[[1, 2], [3, 4]]], [[[1, 2, 3, 4]]], [[[1], [2], [3]]], [[[1, 2], [3, 4], [5, 6]]],
        [[[1, 2, 3], [4, 5, 6]]]],
 gen=[{"seed": 5211, "count": 1, "args": [grid(600, 600, -1000000000, 1000000000)]},
      {"seed": 5212, "count": 1, "args": [grid(1, 100000, -1000, 1000)]},
      {"seed": 5213, "count": 1, "args": [grid(100000, 1, -1000, 1000)]},
      {"seed": 5214, "count": 1, "args": [grid(400, 900, -1000, 1000)]}],
 cross=[{"seed": 711, "count": 150, "args": [grid(4, 5, -9, 9)]},
        {"seed": 712, "count": 100, "args": [grid(1, 6, -9, 9)]},
        {"seed": 713, "count": 100, "args": [grid(6, 1, -9, 9)]},
        {"seed": 714, "count": 100, "args": [grid(3, 3, -9, 9)]}],
 ref="""
    public int[] diagonalZigzag(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] out = new int[rows * cols];
        int at = 0;
        for (int d = 0; d <= rows + cols - 2; d++) {              // every cell of one diagonal has r + c == d
            int lowest = Math.min(d, rows - 1), highest = Math.max(0, d - cols + 1);
            if (d % 2 == 0)
                for (int r = lowest; r >= highest; r--) out[at++] = grid[r][d - r];   // up and to the right
            else
                for (int r = highest; r <= lowest; r++) out[at++] = grid[r][d - r];   // down and to the left
        }
        return out;
    }""",
 brute="""
    public int[] diagonalZigzag(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        List<List<Integer>> diagonals = new ArrayList<>();        // every diagonal collected in a list first
        for (int d = 0; d <= rows + cols - 2; d++) diagonals.add(new ArrayList<>());
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) diagonals.get(r + c).add(grid[r][c]);
        int[] out = new int[rows * cols];
        int at = 0;
        for (int d = 0; d < diagonals.size(); d++) {
            List<Integer> cells = diagonals.get(d);
            if (d % 2 == 0) Collections.reverse(cells);           // the even diagonals run the other way
            for (int x : cells) out[at++] = x;
        }
        return out;
    }""")

# ============================== Stage 5: mixed review ==============================
prob(slug="double-exists", stage=5, title="Twice as Big", difficulty="Easy",
 whats="Mixed review: the one-step lookup of Seen Before?, where the partner you are hunting for is twice the current value — or half of it.",
 f=fn("hasDouble", "boolean", ("int[]", "nums")),
 statement="""
An auditor is handed the amounts on a receipt and wants to know whether any one line is exactly double another line.

Return `true` if there are two **different** positions `i` and `j` with `nums[i] == 2 * nums[j]`, and `false` otherwise.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["What single question about “everything I have passed so far” would settle each line in one step?",
        "For the amount x there are two lines that would answer it. Which two?",
        "Work your method through on a receipt of two zeros, and then on a receipt of one zero."],
 trigger="“Is some value twice another?” → walk once, asking a set about 2x and x / 2 before adding x.",
 examples=[([[3, 1, 7, 6]], True, "6 is twice 3."),
           ([[2, 5, 9]], False, ""),
           ([[0, 0]], True, "Zero is twice zero, and the two zeros are at different positions.")],
 tests=[[[0]], [[0, 0, 0]], [[1]], [[-4, -2]], [[1000000000, 500000000]], [[3, 5, 7]]],
 # every amount over half the maximum: its double is out of range and its half is below the minimum,
 # so no pair can exist anywhere and a nested loop runs to the very end
 gen=[{"seed": 5221, "count": 1, "args": [arr(200000, 500000001, 1000000000)]},
      {"seed": 5222, "count": 1, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 5223, "count": 1, "args": [arr(200000, 1, 100)]},
      {"seed": 5224, "count": 1, "args": [arr(200000, 500000001, 1000000000)]}],
 cross=[{"seed": 721, "count": 250, "args": [arrr(1, 10, -8, 8)]},
        {"seed": 722, "count": 150, "args": [arrr(1, 12, -3, 3)]}],
 ref="""
    public boolean hasDouble(int[] nums) {
        Set<Long> seen = new HashSet<>();
        for (int value : nums) {
            long x = value;
            if (seen.contains(2 * x)) return true;               // something twice this came earlier
            if (x % 2 == 0 && seen.contains(x / 2)) return true; // or this is twice something earlier
            seen.add(x);
        }
        return false;
    }""",
 brute="""
    public boolean hasDouble(int[] nums) {
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < nums.length; j++)
                if (i != j && nums[i] == 2L * nums[j]) return true;
        return false;
    }""")

prob(slug="fair-swap", stage=5, title="Make the Totals Match", difficulty="Easy",
 whats="Mixed review: rearranging a condition until one side names only the value you are holding, then asking a set for the other side — the move behind Steady Pairs and Pair With a Given Sum both.",
 f=fn("fairSwap", "int[]", ("int[]", "a"), ("int[]", "b")),
 statement="""
Two teams have scored some points each, listed in `a` and `b`. The referee will move exactly one score from `a` over to `b` and one score from `b` over to `a`, so that afterwards the two teams have the **same total**.

Return `[x, y]`, the score taken from `a` and the score taken from `b`. If several swaps work, return the one with the **smallest `x`**; if there is still a tie, the one with the **smallest `y`**. Return an empty array if no single swap can level the totals.
""", constraints=["1 <= a.length <= 2 * 10^5", "1 <= b.length <= 2 * 10^5",
                  "-10^9 <= a[i], b[j] <= 10^9"],
 hints=["Write down the two totals after the swap, in terms of the old totals and of x and y. When are they equal?",
        "That boils down to one fixed quantity. So once you have picked x, how much choice is left over y?",
        "What happens when the two totals differ by an odd amount?"],
 trigger="“Swap one item from each side to level two totals” → work out the required difference, then look it up in a set.",
 examples=[([[1, 2], [3, 4]], [1, 3], "Trading the 1 for the 3 leaves 5 points on each side."),
           ([[1], [2]], [], "The totals differ by one, which no swap can even out."),
           ([[2, 2], [2, 2]], [2, 2], "They already match, and swapping two equal scores keeps them matching.")],
 tests=[[[1], [1]], [[1], [3]], [[5, 5], [1, 9]], [[0], [0]], [[-1000000000], [1000000000]],
        [[1, 2, 3], [4, 5, 6]]],
 gen=[{"seed": 5231, "count": 1, "args": [arr(200000, 1, 1000000000), arr(200000, 1, 1000000000)]},
      {"seed": 5232, "count": 1, "args": [arr(200000, 1, 100), arr(200000, 1, 100)]},
      {"seed": 5233, "count": 1, "args": [arr(200000, 1, 1), arr(200000, 1, 1)]},
      {"seed": 5234, "count": 1, "args": [arr(200000, -1000, 1000), arr(200000, -1000, 1000)]}],
 cross=[{"seed": 731, "count": 250, "args": [arrr(1, 10, -6, 6), arrr(1, 10, -6, 6)]},
        {"seed": 732, "count": 150, "args": [arrr(1, 8, 1, 5), arrr(1, 8, 1, 5)]}],
 ref="""
    public int[] fairSwap(int[] a, int[] b) {
        long sumA = 0, sumB = 0;
        for (int x : a) sumA += x;
        for (int y : b) sumB += y;
        long apart = sumA - sumB;
        if (apart % 2 != 0) return new int[0];                   // a swap always moves an even amount
        long step = apart / 2;                                   // the swap has to satisfy x - y == step
        Set<Long> inB = new HashSet<>();
        for (int y : b) inB.add((long) y);
        long bestX = Long.MAX_VALUE;
        for (int x : a) if (inB.contains(x - step)) bestX = Math.min(bestX, x);
        if (bestX == Long.MAX_VALUE) return new int[0];
        return new int[]{(int) bestX, (int) (bestX - step)};      // y follows from x, so the first rule decides
    }""",
 brute="""
    public int[] fairSwap(int[] a, int[] b) {
        long sumA = 0, sumB = 0;
        for (int x : a) sumA += x;
        for (int y : b) sumB += y;
        int[] best = new int[0];
        for (int x : a)
            for (int y : b)                                      // try the swap outright, every way round
                if (sumA - x + y == sumB - y + x
                        && (best.length == 0 || x < best[0] || (x == best[0] && y < best[1])))
                    best = new int[]{x, y};
        return best;
    }""")

prob(slug="unique-letter-counts", stage=5, title="No Two Letters Alike", difficulty="Medium",
 whats="Mixed review: a tally of 26 counts as in Letter Budget, and then a set of the counts themselves — the keys you look things up by do not have to be the letters.",
 f=fn("minDeletions", "int", ("String", "s")),
 statement="""
A sign maker has a line of lowercase text and dislikes coincidences: no two **different** letters may appear the same number of times. Letters that do not appear at all are fine, however many of them there are.

Rubbing out one occurrence of one letter counts as a single move. Return the fewest moves needed.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["What exactly has to end up all different, and how many of those things are there at most?",
        "Deal with the biggest count first. If the count you are holding has already been claimed, what is the cheapest thing to do with it?",
        "Which earlier chapter answers “has this number been claimed already?” in one step?"],
 trigger="“Make the counts themselves unique” → tally the letters, then walk the counts biggest first against a set of the ones already taken.",
 examples=[(["aab"], 0, "a appears twice and b once, which are already different."),
           (["aabb"], 1, "Rubbing out one b leaves the counts 2 and 1."),
           (["aaabbbccc"], 3, "The three counts have to become 3, 2 and 1.")],
 tests=[["a"], ["aa"], ["ab"], ["aaabbb"], ["abcabc"], ["zzzzz"]],
 gen=[{"seed": 5241, "count": 1, "args": [S(200000, WIDE)]},
      {"seed": 5242, "count": 1, "args": [S(200000, "ab")]},
      {"seed": 5243, "count": 1, "args": [S(200000, "a")]},
      {"seed": 5244, "count": 1, "args": [S(200000, "abcdefghij")]}],
 cross=[{"seed": 741, "count": 250, "args": [Sr(1, 12, "abc")]},
        {"seed": 742, "count": 150, "args": [Sr(1, 10, "abcdef")]},
        {"seed": 743, "count": 100, "args": [Sr(1, 6, "ab")]}],
 ref="""
    public int minDeletions(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        Integer[] order = new Integer[26];
        for (int c = 0; c < 26; c++) order[c] = count[c];
        Arrays.sort(order, Comparator.reverseOrder());           // spend the biggest counts first
        Set<Integer> taken = new HashSet<>();
        int moves = 0;
        for (int times : order)
            while (times > 0 && !taken.add(times)) {             // this count is claimed: rub one more out
                times--;
                moves++;
            }
        return moves;
    }""",
 brute="""
    public int minDeletions(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        for (int i = 0; i < 26; i++)                             // selection sort, biggest first
            for (int j = i + 1; j < 26; j++)
                if (count[j] > count[i]) {
                    int t = count[i];
                    count[i] = count[j];
                    count[j] = t;
                }
        int moves = 0, allowed = Integer.MAX_VALUE;
        for (int times : count) {                                // each kept count must come in under the last
            int keep = Math.min(times, Math.max(allowed, 0));
            moves += times - keep;
            allowed = keep - 1;
        }
        return moves;
    }""")

prob(slug="equal-distance-triples", stage=5, title="Equally Far Apart", difficulty="Medium",
 whats="Mixed review: grouping by a computed key and counting the pairs inside each group, as in Pairs With a Divisible Sum — only the key is a distance and the grouping starts afresh for every point.",
 f=fn("countEqualDistanceTriples", "long", ("int[][]", "points")),
 statement="""
A surveyor has the coordinates of some markers on a flat site, given as `[x, y]`. A **sighting** is an ordered triple of three different markers `(i, j, k)` in which marker `i` stands exactly as far from marker `j` as it does from marker `k`.

Return the number of sightings. The triples are ordered, so `(i, j, k)` and `(i, k, j)` count separately. Two markers may sit at the same spot.
""", constraints=["1 <= points.length <= 2000", "points[i].length == 2",
                  "-10^4 <= points[i][0], points[i][1] <= 10^4"],
 hints=["The first marker of a triple plays a different part from the other two. So what should you fix first?",
        "With marker i fixed, what do you need to know about the rest — and which earlier chapter gives you “how many share this key?”",
        "If m markers all stand the same distance from i, how many sightings does that give? And should you compare distances, or something you can hold exactly?"],
 trigger="“Count triples where two distances match” → fix the first point, tally the squared distances, and pair up inside each tally.",
 examples=[([[[0, 0], [1, 0], [-1, 0]]], 2,
            "Marker 0 is one unit from each of the others, giving the sightings (0, 1, 2) and (0, 2, 1)."),
           ([[[0, 0], [1, 0]]], 0, "A sighting needs three different markers."),
           ([[[0, 0], [0, 0], [0, 0]]], 6, "Every marker stands on every other, so all six orderings count.")],
 tests=[[[[0, 0]]], [[[0, 0], [1, 1]]], [[[0, 0], [1, 0], [0, 1]]], [[[0, 0], [2, 0], [-2, 0], [0, 2]]],
        [[[10000, 10000], [-10000, -10000], [10000, -10000]]], [[[1, 1], [1, 1], [2, 2], [2, 2]]]],
 gen=[{"seed": 5251, "count": 1, "args": [grid(2000, 2, -10000, 10000)]},
      {"seed": 5252, "count": 1, "args": [grid(2000, 2, -20, 20)]},
      {"seed": 5253, "count": 1, "args": [grid(2000, 2, 0, 0)]},
      {"seed": 5254, "count": 1, "args": [grid(2000, 2, -3, 3)]}],
 cross=[{"seed": 751, "count": 250, "args": [grid(8, 2, -4, 4)]},
        {"seed": 752, "count": 150, "args": [grid(6, 2, -2, 2)]},
        {"seed": 753, "count": 100, "args": [grid(5, 2, -10, 10)]}],
 ref="""
    public long countEqualDistanceTriples(int[][] points) {
        long triples = 0;
        Map<Long, Integer> atDistance = new HashMap<>();
        for (int i = 0; i < points.length; i++) {
            atDistance.clear();
            for (int j = 0; j < points.length; j++) {
                if (i == j) continue;
                long dx = points[i][0] - points[j][0], dy = points[i][1] - points[j][1];
                atDistance.merge(dx * dx + dy * dy, 1, Integer::sum);   // the square stays a whole number
            }
            // m markers at one distance can be picked as the second and third of the triple m * (m - 1) ways
            for (int many : atDistance.values()) triples += (long) many * (many - 1);
        }
        return triples;
    }""",
 brute="""
    public long countEqualDistanceTriples(int[][] points) {
        int n = points.length;
        long triples = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                for (int k = 0; k < n; k++) {
                    if (i == j || i == k || j == k) continue;
                    if (squared(points[i], points[j]) == squared(points[i], points[k])) triples++;
                }
        return triples;
    }

    private long squared(int[] p, int[] q) {
        long dx = p[0] - q[0], dy = p[1] - q[1];
        return dx * dx + dy * dy;
    }""")


# ---------------------------------------------------------------- writing and renumbering
# Matched and rewritten on BYTES: the existing problem.json files use CRLF, and a text-mode round trip
# would quietly rewrite every line ending in the file instead of just this one number.
ORDER_LINE = re.compile(rb'^( "order": )\d+(,\r?)$', re.M)

def write_new(d, p, order):
    meta = {"slug": p["slug"], "topic": "hashing", "stage": p["stage"], "order": order, "title": p["title"],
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
