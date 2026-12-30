"""Practice expansion for the Sliding Window problem book: +26 rungs, then the whole book is renumbered.

Run:  python3 tools/book_sliding_window_practice.py

The 25 problems the book already had are NOT regenerated - user progress is keyed by slug, so their slug,
statement, solutions and tests must stay exactly as they are. For those this script changes two things only:
the `"order"` line of problem.json (a targeted line rewrite done on BYTES, so the file's CRLF endings and every
other byte survive untouched) and the NN- prefix of the directory.

New rungs are inserted at the positions below and come in four kinds: TWIN (same idea, new disguise), BRIDGE (a
smaller step before a harder rung), NEW (a pattern the book did not have) and REVIEW (stage 6, whose statements
say nothing about which idea applies). Every new whatsNew names the earlier rung it repeats or extends - that
link is the point of the expansion.

Part A of the brief was truncated mid-word after "- after longest-repeat-after-chang", so four rungs arrived
late, in a follow-up: raise-to-match (Stage 1) and shortest-k-copies, shortest-all-values and
rebalance-letters (Stage 2). They are in BOOK at the positions given, which is all it took - this script
renumbers the whole book idempotently and progress is keyed by slug, so the rungs committed before them just
shifted order.
"""
import json, os, re, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "sliding-window")

# ---------------------------------------------------------------- the whole book, in final order
BOOK = [
    (0, ["best-average-window", "vowel-window", "group-the-ones", "threshold-windows", "diverse-windows",
         "fewest-repaints", "take-from-ends", "circular-neighbour-sums", "anagram-starts",
         "best-distinct-window"]),
    (1, ["longest-unique-run", "longest-ones-k-flips", "longest-sum-within", "longest-two-types",
         "longest-k-distinct", "best-unique-sum", "longest-limited-copies", "budget-substring",
         "one-adjacent-repeat", "longest-repeat-after-changes", "raise-to-match"]),
    (2, ["shortest-sum-at-least", "shortest-k-copies", "zero-from-ends", "shortest-all-values",
         "smallest-covering-window", "rebalance-letters"]),
    (3, ["product-below-k", "count-sum-within", "score-below-k", "all-three-letters",
         "count-equal-pairs-windows", "max-at-least-k-times", "count-all-distinct"]),
    (4, ["binary-sum-goal", "count-sum-between", "k-odd-subarrays", "bounded-maximum",
         "exactly-k-distinct", "exactly-k-letters"]),
    (5, ["first-negative-each-window", "window-maximums", "window-range-sum", "steady-stretch",
         "count-steady-windows", "jump-best-score", "window-medians"]),
    (6, ["smallest-spread-k", "centered-averages", "zigzag-stretch", "two-best-windows"]),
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

def bits(n):
    return {"kind": "bits", "n": n}

def bitsr(nmin, nmax):
    return {"kind": "bits", "nMin": nmin, "nMax": nmax}

def I(lo, hi):
    return {"kind": "int", "min": lo, "max": hi}

def K(v):
    return {"kind": "const", "value": v}

def S(n, alpha, **opt):
    return {"kind": "string", "n": n, "alphabet": alpha, **opt}

def Sr(nmin, nmax, alpha):
    return {"kind": "string", "nMin": nmin, "nMax": nmax, "alphabet": alpha}

def choice(n, values):
    return {"kind": "choiceArray", "n": n, "values": values}

def choice_r(nmin, nmax, values):
    return {"kind": "choiceArray", "nMin": nmin, "nMax": nmax, "values": values}

WIDE = "abcdefghijklmnopqrstuvwxyz"

# ============================== Stage 0: fixed-size window ==============================
prob(slug="group-the-ones", stage=0, title="Group the Ones Together", difficulty="Medium",
 whats="Vowels in a Window counted one kind of entry inside a fixed window; here the window's size is decided by the data — how many 1s there are — and it slides round the end of the array and back to the start.",
 f=fn("minSwapsCircular", "int", ("int[]", "bits")),
 statement="""
Seats around a round table are marked `1` where someone is sitting and `0` where the seat is empty. A swap exchanges the contents of any two seats, and the hosts want everybody sitting in one unbroken block around the table.

Return the fewest swaps needed. Return `0` if nobody is sitting at all.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits[i] is 0 or 1"],
 hints=["Once everyone is in one block, how long is that block — and does that depend on where it ends up?",
        "So you are looking for the best place to put a window of that fixed length. What makes one place better than another?",
        "The table is round. How do you let the window run off the end and carry on at the start?"],
 trigger="“Group all the marks together with swaps” → a window as wide as the number of marks, slid round the circle.",
 examples=[([[1, 0, 1, 0, 1]], 1, "Three people, and some run of three seats already holds two of them."),
           ([[0, 0, 0]], 0, "Nobody is sitting, so nothing has to move."),
           ([[1, 1, 0, 1]], 0, "Running past the end, the last person already sits beside the first two.")],
 tests=[[[1]], [[0]], [[1, 1]], [[1, 0, 1]], [[0, 1, 0, 1, 0, 1]], [[1, 1, 1, 1]]],
 # about half the seats taken makes the window ~n/2 wide, so counting it afresh each time costs n * n / 2
 gen=[{"seed": 7001, "count": 2, "args": [bits(200000)]},
      {"seed": 7002, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 7003, "count": 1, "args": [choice(200000, [1, 1, 1, 0])]}],
 cross=[{"seed": 1101, "count": 250, "args": [bitsr(1, 12)]},
        {"seed": 1102, "count": 150, "args": [bitsr(1, 7)]}],
 ref="""
    public int minSwapsCircular(int[] bits) {
        int n = bits.length, seated = 0;
        for (int b : bits) seated += b;
        if (seated == 0) return 0;
        int inside = 0;
        for (int i = 0; i < seated; i++) inside += bits[i];
        int best = inside;
        for (int start = 1; start < n; start++) {            // slide the window once round the table
            inside -= bits[start - 1];
            inside += bits[(start + seated - 1) % n];
            best = Math.max(best, inside);
        }
        return seated - best;                                 // the empty seats left inside the best block
    }""",
 brute="""
    public int minSwapsCircular(int[] bits) {
        int n = bits.length, seated = 0;
        for (int b : bits) seated += b;
        if (seated == 0) return 0;
        int best = 0;
        for (int start = 0; start < n; start++) {             // count the block again at every seat
            int inside = 0;
            for (int t = 0; t < seated; t++) inside += bits[(start + t) % n];
            best = Math.max(best, inside);
        }
        return seated - best;
    }""")

prob(slug="diverse-windows", stage=0, title="Windows With Enough Variety", difficulty="Medium",
 whats="Windows Above a Threshold counted the windows that passed a test on their total; the test here is how many DIFFERENT values a window holds, so the slide carries a tally that has to lose keys as they fall to zero.",
 f=fn("countDiverseWindows", "int", ("int[]", "nums"), ("int", "k"), ("int", "m")),
 statement="""
A radio schedule is a list of track ids. A stretch of `k` tracks in a row is **varied** when it uses at least `m` different ids.

Return how many stretches of exactly `k` tracks are varied.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "1 <= m <= k", "1 <= nums[i] <= 10^9"],
 hints=["Two neighbouring stretches differ by two tracks only. Which ones?",
        "A tally tells you how often each id sits in the window. Which single fact about that tally do you actually want?",
        "An id whose count drops to zero is still a key in the tally. Why does that ruin the fact you want?"],
 trigger="“Count fixed windows with enough distinct values” → slide a tally, deleting keys that reach zero.",
 examples=[([[1, 2, 1, 3], 2, 2], 3, "Each neighbouring pair happens to use two different ids."),
           ([[1, 1, 1], 2, 2], 0, "Every pair is the same track twice."),
           ([[1, 2, 3], 3, 2], 1, "")],
 tests=[[[1], 1, 1], [[1, 1], 2, 1], [[1, 1], 2, 2], [[1, 2, 3], 1, 1], [[5, 5, 5, 5], 2, 1],
        [[1, 2, 1, 2], 3, 2]],
 gen=[{"seed": 7011, "count": 1, "args": [arr(200000, 1, 1000000000), K(100000), K(100000)]},
      {"seed": 7012, "count": 1, "args": [arr(200000, 1, 50), K(100000), K(40)]},
      {"seed": 7013, "count": 1, "args": [arr(200000, 1, 1000000000), K(100000), K(1)]},
      {"seed": 7014, "count": 1, "args": [arr(200000, 1, 5), K(99999), K(5)]}],
 # fixed lengths and a pinned m, so every input really satisfies m <= k <= nums.length
 cross=[{"seed": 1111, "count": 100, "args": [arr(10, 1, 5), I(3, 10), K(3)]},
        {"seed": 1112, "count": 100, "args": [arr(10, 1, 3), I(2, 10), K(2)]},
        {"seed": 1113, "count": 80, "args": [arr(6, 1, 4), I(1, 6), K(1)]},
        {"seed": 1114, "count": 60, "args": [arr(8, 1, 8), I(4, 8), K(4)]}],
 ref="""
    public int countDiverseWindows(int[] nums, int k, int m) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        int varied = 0;
        for (int r = 0; r < nums.length; r++) {
            inWindow.merge(nums[r], 1, Integer::sum);
            if (r >= k) {
                int gone = nums[r - k];
                if (inWindow.merge(gone, -1, Integer::sum) == 0) inWindow.remove(gone);   // or size() lies
            }
            if (r >= k - 1 && inWindow.size() >= m) varied++;
        }
        return varied;
    }""",
 brute="""
    public int countDiverseWindows(int[] nums, int k, int m) {
        int varied = 0;
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();               // rebuilt from scratch for every stretch
            for (int t = 0; t < k; t++) seen.add(nums[start + t]);
            if (seen.size() >= m) varied++;
        }
        return varied;
    }""")

prob(slug="circular-neighbour-sums", stage=0, title="Neighbour Sums Round a Ring", difficulty="Easy",
 whats="Take k Cards From the Ends also read a fixed count of values from two different directions; here the reading wraps round a ring, so one window slides round it once whichever way k points.",
 f=fn("neighbourSums", "long[]", ("int[]", "code"), ("int", "k")),
 statement="""
Sensors are mounted in a ring and each reports a reading. A control panel replaces every reading by a summary of its neighbours:

- if `k` is positive, the total of the **next** `k` readings round the ring;
- if `k` is negative, the total of the **previous** `|k|` readings round the ring;
- if `k` is zero, every entry becomes `0`.

Return the panel's array.
""", constraints=["1 <= code.length <= 2 * 10^5", "-10^4 <= code[i] <= 10^4",
                  "|k| < code.length"],
 hints=["For two neighbouring positions, how much do the two sets of readings being added up overlap?",
        "So what is the cheapest way to get from one entry's total to the next one's?",
        "The sensors form a ring. What arithmetic lets an index run off the end and reappear at the start?"],
 trigger="“Sum of the k neighbours of every position in a ring” → one window slid round the circle with modular indexes.",
 examples=[([[1, 2, 3, 4], 2], [5, 7, 5, 3], "The first entry adds the next two readings, 2 and 3."),
           ([[1, 2, 3, 4], -1], [4, 1, 2, 3], "A negative k looks backwards instead."),
           ([[5, 7], 0], [0, 0], "A k of zero wipes everything out.")],
 tests=[[[1], 0], [[1, 2], 1], [[1, 2], -1], [[1, 2, 3], 2], [[0, 0, 0], 1], [[10, 20, 30, 40, 50], -3]],
 gen=[{"seed": 7021, "count": 1, "args": [arr(200000, -10000, 10000), K(100000)]},
      {"seed": 7022, "count": 1, "args": [arr(200000, -10000, 10000), K(-100000)]},
      {"seed": 7023, "count": 1, "args": [arr(200000, -10000, 10000), K(199999)]},
      {"seed": 7024, "count": 1, "args": [arr(200000, 7, 7), K(0)]}],
 # fixed lengths, so every k drawn really satisfies |k| < code.length
 cross=[{"seed": 1121, "count": 250, "args": [arr(9, -20, 20), I(-8, 8)]},
        {"seed": 1122, "count": 150, "args": [arr(5, -9, 9), I(-4, 4)]},
        {"seed": 1123, "count": 60, "args": [arr(1, -5, 5), K(0)]}],
 ref="""
    public long[] neighbourSums(int[] code, int k) {
        int n = code.length;
        long[] out = new long[n];
        if (k == 0) return out;
        int size = Math.abs(k);
        // for a positive k the window for position 0 is 1..size; for a negative one it is n-size..n-1
        int start = k > 0 ? 1 : n - size;
        long window = 0;
        for (int t = 0; t < size; t++) window += code[(start + t) % n];
        out[0] = window;
        for (int i = 1; i < n; i++) {
            window -= code[(start + i - 1) % n];
            window += code[(start + i + size - 1) % n];
            out[i] = window;
        }
        return out;
    }""",
 brute="""
    public long[] neighbourSums(int[] code, int k) {
        int n = code.length;
        long[] out = new long[n];
        if (k == 0) return out;
        int size = Math.abs(k);
        for (int i = 0; i < n; i++) {                          // add the neighbours up again at every position
            long sum = 0;
            for (int t = 1; t <= size; t++)
                sum += k > 0 ? code[(i + t) % n] : code[((i - t) % n + n) % n];
            out[i] = sum;
        }
        return out;
    }""")

prob(slug="best-distinct-window", stage=0, title="Best Window With No Repeats", difficulty="Medium",
 whats="Where a Rearrangement Appears slid a fixed window carrying a tally; this one carries a tally AND a running total, plus a count of how many values inside are doubled up.",
 f=fn("bestDistinctWindow", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A gallery hangs exactly `k` paintings in a row from its catalogue order, and will not hang two copies of the same work. Each painting has a value.

Return the largest total value such a run of `k` can have, or `0` if every run of `k` repeats something.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9"],
 hints=["Keeping the total as the window slides is the easy half. Which earlier rung does that?",
        "The hard half is knowing whether anything inside is doubled up. What would a tally tell you, and how fast can you ask it?",
        "Rather than asking the whole tally each time, what single number could you keep up to date as values come and go?"],
 trigger="“Best fixed window with no repeated value” → slide a sum, a tally, and a count of doubled-up values.",
 examples=[([[1, 2, 3, 2], 3], 6, "The first three are all different and total 6; the next three repeat the 2."),
           ([[1, 1, 1], 2], 0, "No run of two holds different works."),
           ([[4], 1], 4, "")],
 tests=[[[1], 1], [[1, 1], 1], [[1, 1], 2], [[5, 5, 5, 5], 2], [[1, 2, 3, 4], 4], [[7, 7, 1], 2]],
 gen=[{"seed": 7031, "count": 1, "args": [arr(200000, 1, 1000000000), K(100000)]},
      {"seed": 7032, "count": 1, "args": [arr(200000, 1, 100), K(100000)]},
      {"seed": 7033, "count": 1, "args": [arr(200000, 1, 1000000000), K(1)]},
      {"seed": 7034, "count": 1, "args": [arr(200000, 7, 7), K(99999)]}],
 cross=[{"seed": 1131, "count": 250, "args": [arr(10, 1, 6), I(1, 10)]},
        {"seed": 1132, "count": 150, "args": [arr(6, 1, 3), I(1, 6)]},
        {"seed": 1133, "count": 60, "args": [arr(1, 1, 4), K(1)]}],
 ref="""
    public long bestDistinctWindow(int[] nums, int k) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        long sum = 0, best = 0;
        int doubled = 0;                                       // how many values sit inside more than once
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            if (inWindow.merge(nums[r], 1, Integer::sum) == 2) doubled++;
            if (r >= k) {
                int gone = nums[r - k];
                sum -= gone;
                if (inWindow.merge(gone, -1, Integer::sum) == 1) doubled--;
                if (inWindow.get(gone) == 0) inWindow.remove(gone);
            }
            if (r >= k - 1 && doubled == 0) best = Math.max(best, sum);
        }
        return best;
    }""",
 brute="""
    public long bestDistinctWindow(int[] nums, int k) {
        long best = 0;
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();                // checked and totalled again for every run
            long sum = 0;
            for (int t = 0; t < k; t++) {
                seen.add(nums[start + t]);
                sum += nums[start + t];
            }
            if (seen.size() == k) best = Math.max(best, sum);
        }
        return best;
    }""")

# ============================== Stage 1: longest valid window ==============================
prob(slug="longest-sum-within", stage=1, title="Longest Stretch Under a Total", difficulty="Easy",
 whats="Longest Run of Ones After k Flips shrank the window while a counter sat over budget; the counter here is simply the window's running total.",
 f=fn("longestSumWithin", "int", ("int[]", "nums"), ("long", "limit")),
 statement="""
A lorry picks up parcels from a line of depots, taking a run of consecutive depots, and must not exceed its weight allowance.

Given the weight at each depot, return the length of the longest run whose total weight is at most `limit`. Every weight is zero or more.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9",
                  "0 <= limit <= 10^18"],
 hints=["Grow the run by one depot on the right. What is the only thing that can now be wrong?",
        "When the total is too big, which end should give way, and why that one?",
        "Why is it safe for the left end never to move back?"],
 trigger="“Longest run under a running total” → grow on the right, shrink from the left while it is over.",
 examples=[([[1, 2, 3], 3], 2, "The 1 and the 2 together reach exactly 3."),
           ([[5], 1], 0, "Even one depot is over the allowance."),
           ([[0, 0, 0], 0], 3, "")],
 tests=[[[1], 1], [[1], 0], [[0], 0], [[1, 1, 1], 2], [[1000000000, 1000000000], 1000000000],
        [[1, 2, 3, 4], 10]],
 gen=[{"seed": 7041, "count": 1, "args": [arr(200000, 0, 1000000000), K(1000000000000000000)]},
      {"seed": 7042, "count": 1, "args": [arr(200000, 0, 1000), K(100000000)]},
      {"seed": 7043, "count": 1, "args": [arr(200000, 1, 1000000000), K(0)]},
      {"seed": 7044, "count": 1, "args": [arr(200000, 0, 0), K(0)]}],
 cross=[{"seed": 1141, "count": 100, "args": [arrr(1, 12, 0, 8), K(10)]},
        {"seed": 1142, "count": 100, "args": [arrr(1, 12, 0, 8), K(0)]},
        {"seed": 1143, "count": 80, "args": [arrr(1, 8, 0, 3), K(5)]},
        {"seed": 1144, "count": 60, "args": [arrr(1, 8, 1, 4), K(100)]}],
 ref="""
    public int longestSumWithin(int[] nums, long limit) {
        long sum = 0;
        int left = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > limit) sum -= nums[left++];           // weights are never negative, so this settles it
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestSumWithin(int[] nums, long limit) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {    // total every run again from scratch
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum <= limit) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }""")

prob(slug="longest-k-distinct", stage=1, title="Longest Stretch of k Kinds", difficulty="Medium",
 whats="Longest Stretch of Two Kinds with the 2 turned into a parameter: the window shrinks while it holds more than k different letters.",
 f=fn("longestAtMostKDistinct", "int", ("String", "s"), ("int", "k")),
 statement="""
A conveyor carries items, each marked with a letter for its type, and a sorting machine downstream can only handle `k` types at once.

Return the length of the longest run of consecutive items using at most `k` different letters.
""", constraints=["1 <= s.length <= 2 * 10^5", "1 <= k <= 26",
                  "s consists of lowercase English letters"],
 hints=["Which earlier rung is this exactly, when k is 2?",
        "What did that rung do the moment a third kind appeared, and what is the matching move here?",
        "How do you know how many different letters the window holds without counting them all each time?"],
 trigger="“Longest run with at most k distinct”  → a tally, shrinking from the left while more than k keys are live.",
 examples=[(["abcba", 2], 3, "The middle three items use only b and c."),
           (["aaaa", 1], 4, ""),
           (["abc", 3], 3, "")],
 tests=[["a", 1], ["ab", 1], ["ab", 2], ["aabbcc", 2], ["abcdefghij", 1], ["zzzz", 26]],
 gen=[{"seed": 7051, "count": 1, "args": [S(200000, WIDE), K(13)]},
      {"seed": 7052, "count": 1, "args": [S(200000, "abc"), K(2)]},
      {"seed": 7053, "count": 1, "args": [S(200000, WIDE), K(1)]},
      {"seed": 7054, "count": 1, "args": [S(200000, "ab"), K(26)]}],
 cross=[{"seed": 1151, "count": 250, "args": [Sr(1, 12, "abcd"), I(1, 26)]},
        {"seed": 1152, "count": 150, "args": [Sr(1, 8, "abc"), I(1, 3)]}],
 ref="""
    public int longestAtMostKDistinct(String s, int k) {
        int[] count = new int[26];
        int kinds = 0, left = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            if (count[s.charAt(r) - 'a']++ == 0) kinds++;      // a kind that was absent is now present
            while (kinds > k)
                if (--count[s.charAt(left++) - 'a'] == 0) kinds--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestAtMostKDistinct(String s, int k) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {     // count the kinds of every run again
            Set<Character> kinds = new HashSet<>();
            for (int end = start; end < s.length(); end++) {
                kinds.add(s.charAt(end));
                if (kinds.size() <= k) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }""")

prob(slug="longest-limited-copies", stage=1, title="Longest Stretch With a Quota", difficulty="Medium",
 whats="Best Total Without a Repeat allowed each value once; allowing k copies means shrinking only while the value you have just added is the one over its quota.",
 f=fn("longestLimitedCopies", "int", ("int[]", "nums"), ("int", "k")),
 statement="""
A playlist generator takes a run of consecutive tracks from a catalogue, and will not let any one artist id appear more than `k` times in that run.

Return the length of the longest run in which no id appears more than `k` times.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= k <= nums.length",
                  "1 <= nums[i] <= 10^9"],
 hints=["You have just added one track on the right. Which ids could possibly be over quota now?",
        "So what exactly should the condition of the shrinking loop be?",
        "Which earlier rung is this when k is 1?"],
 trigger="“Longest run where nothing repeats more than k times” → a tally, shrinking while the value just added is over.",
 examples=[([[1, 2, 1, 2, 1], 2], 4, "The first four hold each id twice; the last track makes three 1s."),
           ([[1, 1, 1], 1], 1, ""),
           ([[1, 2, 3], 3], 3, "")],
 tests=[[[1], 1], [[1, 1], 1], [[1, 1], 2], [[2, 2, 2, 2], 2], [[1, 2, 1, 2, 1, 2], 3], [[5], 1]],
 gen=[{"seed": 7061, "count": 1, "args": [arr(200000, 1, 50), K(1000)]},
      {"seed": 7062, "count": 1, "args": [arr(200000, 1, 1000000000), K(1)]},
      {"seed": 7063, "count": 1, "args": [arr(200000, 1, 2), K(50000)]},
      {"seed": 7064, "count": 1, "args": [arr(200000, 7, 7), K(100000)]}],
 cross=[{"seed": 1161, "count": 250, "args": [arr(10, 1, 4), I(1, 10)]},
        {"seed": 1162, "count": 150, "args": [arr(8, 1, 3), I(1, 8)]}],
 ref="""
    public int longestLimitedCopies(int[] nums, int k) {
        Map<Integer, Integer> count = new HashMap<>();
        int left = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            count.merge(nums[r], 1, Integer::sum);
            // only the id just added can have gone over, so that is the only one worth testing
            while (count.get(nums[r]) > k) count.merge(nums[left++], -1, Integer::sum);
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestLimitedCopies(int[] nums, int k) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {    // tally every run again from scratch
            Map<Integer, Integer> count = new HashMap<>();
            for (int end = start; end < nums.length; end++) {
                count.merge(nums[end], 1, Integer::sum);
                if (count.get(nums[end]) > k) break;
                best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }""")

prob(slug="one-adjacent-repeat", stage=1, title="At Most One Stutter", difficulty="Medium",
 whats="Longest Stretch Within Budget shrank while a running cost sat too high; the cost here is how many neighbouring equal pairs the window contains, and the budget is exactly one.",
 f=fn("longestOneRepeat", "int", ("String", "s")),
 statement="""
A proof-reader will tolerate one **stutter** in a passage — one place where a letter is immediately followed by the same letter — but not two.

Return the length of the longest run of consecutive characters of `s` holding at most one such place.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["What exactly is being counted — repeated letters, or something about neighbouring pairs?",
        "When you extend the window on the right, which single pair might be new?",
        "When you give ground on the left, which pair stops counting?"],
 trigger="“At most one neighbouring repeat” → a window counting adjacent equal pairs, shrunk while that count is 2.",
 examples=[(["aabb"], 3, "Either aab or abb holds just the one stutter."),
           (["abc"], 3, "No two neighbours are alike at all."),
           (["aaaa"], 2, "")],
 tests=[["a"], ["aa"], ["aaa"], ["abab"], ["aabbaa"], ["abba"]],
 # with no two neighbours alike the brute never meets a second stutter, so it never breaks out early and
 # really does walk every run: a plain random string lets it escape after a handful of characters
 gen=[{"seed": 7071, "count": 1, "args": [S(200000, "ab", distinctNeighbours=True)]},
      {"seed": 7072, "count": 1, "args": [S(200000, WIDE, distinctNeighbours=True)]},
      {"seed": 7073, "count": 1, "args": [S(200000, "abc", distinctNeighbours=True)]},
      {"seed": 7074, "count": 1, "args": [S(200000, "ab")]}],
 cross=[{"seed": 1171, "count": 250, "args": [Sr(1, 12, "ab")]},
        {"seed": 1172, "count": 150, "args": [Sr(1, 8, "abc")]}],
 ref="""
    public int longestOneRepeat(String s) {
        int left = 0, stutters = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            if (r > left && s.charAt(r) == s.charAt(r - 1)) stutters++;   // the pair (r-1, r) is inside now
            while (stutters > 1) {
                if (left + 1 <= r && s.charAt(left) == s.charAt(left + 1)) stutters--;
                left++;
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestOneRepeat(String s) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {     // count the stutters of every run again
            int stutters = 0;
            for (int end = start; end < s.length(); end++) {
                if (end > start && s.charAt(end) == s.charAt(end - 1)) stutters++;
                if (stutters > 1) break;
                best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }""")

prob(slug="raise-to-match", stage=1, title="Raise Them Until They Match", difficulty="Medium",
 whats="Longest Run After k Replacements spent a budget to make a window uniform; the budget here buys +1 steps rather than replacements, which only becomes a window problem once the values are SORTED.",
 f=fn("maxFrequency", "int", ("int[]", "nums"), ("long", "ops")),
 statement="""
A workshop tops up the readings on a row of dials. One operation adds `1` to any single dial, and at most `ops` operations may be used in total.

Return the largest number of dials that can be made to show the same reading.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9",
                  "0 <= ops <= 10^18",
                  "the cost of levelling a group can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["An operation only ever raises a dial. So among the dials you end up matching, which one decides the target reading?",
        "Does the order the dials are written in matter, and what does that let you do first?",
        "Once the readings are in order, what does it cost to lift a whole run of them up to the last one?"],
 trigger="“Make as many equal as possible under a budget of +1 steps” → sort, then a window priced by its top value.",
 examples=[([[1, 2, 4], 5], 3, "Raise the 1 by three and the 2 by two, and all three dials read 4."),
           ([[5, 5, 5], 0], 3, "They already match."),
           ([[1, 10], 2], 1, "Two operations cannot bridge the gap.")],
 tests=[[[1], 0], [[1, 1], 0], [[1, 2], 1], [[1, 1, 1, 1], 100], [[1000000000, 1], 1000000000], [[3, 1, 2], 2]],
 # a budget nothing can exhaust keeps the window whole, so the brute really does price every run
 gen=[{"seed": 7221, "count": 1, "args": [arr(200000, 1, 1000000000), K(1000000000000000000)]},
      {"seed": 7222, "count": 1, "args": [arr(200000, 1, 1000), K(100000000)]},
      {"seed": 7223, "count": 1, "args": [arr(200000, 7, 7), K(0)]},
      {"seed": 7224, "count": 1, "args": [arr(200000, 1, 1000000000), K(0)]}],
 cross=[{"seed": 1321, "count": 100, "args": [arrr(1, 12, 1, 10), K(6)]},
        {"seed": 1322, "count": 100, "args": [arrr(1, 12, 1, 10), K(0)]},
        {"seed": 1323, "count": 80, "args": [arrr(1, 8, 1, 4), K(3)]},
        {"seed": 1324, "count": 60, "args": [arrr(1, 8, 1, 1000), K(1000)]}],
 ref="""
    public int maxFrequency(int[] nums, long ops) {
        Arrays.sort(nums);
        long sum = 0;
        int left = 0, best = 1;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            // lifting the whole window up to nums[r] costs this, since nums[r] is its largest
            while ((long) nums[r] * (r - left + 1) - sum > ops) sum -= nums[left++];
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int maxFrequency(int[] nums, long ops) {
        Arrays.sort(nums);
        int best = 1;
        for (int left = 0; left < nums.length; left++) {
            long sum = 0;
            for (int r = left; r < nums.length; r++) {       // price every run from scratch
                sum += nums[r];
                if ((long) nums[r] * (r - left + 1) - sum <= ops) best = Math.max(best, r - left + 1);
            }
        }
        return best;
    }""")

# ============================== Stage 2: shortest valid window ==============================
prob(slug="shortest-k-copies", stage=2, title="Shortest Stretch With k Copies", difficulty="Easy",
 whats="Shortest Stretch Reaching a Total with a tally in place of a total: the window keeps giving ground on the left while it still holds k copies of x, and the smallest one that does is the answer.",
 f=fn("shortestKCopies", "int", ("int[]", "nums"), ("int", "x"), ("int", "k")),
 statement="""
A production line logs the machine that made each item. An inspector wants the tightest run of consecutive items that still contains at least `k` items from machine `x`.

Return the length of the shortest such run, or `-1` if no run contains that many.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= k <= nums.length",
                  "-10^9 <= nums[i], x <= 10^9"],
 hints=["Which earlier rung finds the shortest run once a running quantity is big enough?",
        "What is the running quantity here, and what does adding one item on the right do to it?",
        "Once a run is good enough, what is worth trying before moving the right-hand end on?"],
 trigger="“Shortest run holding enough of something” → grow on the right, then squeeze from the left while it still qualifies.",
 examples=[([[1, 2, 1, 3, 1], 1, 2], 3, "Either the first two 1s or the last two, three items apart each."),
           ([[1, 1], 1, 2], 2, ""),
           ([[1, 2], 5, 1], -1, "Machine 5 never appears.")],
 tests=[[[1], 1, 1], [[1], 2, 1], [[1, 1, 1], 1, 3], [[2, 1, 2, 1, 2], 2, 2], [[5, 5], 5, 3],
        [[0, 0, 0], 0, 1]],
 # a machine that never appears, and a k about half the line: either way the brute scans to the end
 gen=[{"seed": 7231, "count": 1, "args": [arr(200000, 1, 1000000000), K(-5), K(1)]},
      {"seed": 7232, "count": 1, "args": [arr(200000, 1, 2), K(1), K(100000)]},
      {"seed": 7233, "count": 1, "args": [arr(200000, 1, 1000000000), K(7), K(2)]},
      {"seed": 7234, "count": 1, "args": [arr(200000, 1, 1), K(1), K(200000)]}],
 cross=[{"seed": 1331, "count": 150, "args": [arr(10, 1, 4), I(1, 4), I(1, 10)]},
        {"seed": 1332, "count": 100, "args": [arr(6, 1, 3), I(1, 3), I(1, 6)]},
        {"seed": 1333, "count": 100, "args": [arr(8, 1, 2), K(1), I(1, 8)]}],
 ref="""
    public int shortestKCopies(int[] nums, int x, int k) {
        int left = 0, copies = 0, best = Integer.MAX_VALUE;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == x) copies++;
            while (copies >= k) {                            // squeeze while it is still good enough
                best = Math.min(best, r - left + 1);
                if (nums[left++] == x) copies--;
            }
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }""",
 brute="""
    public int shortestKCopies(int[] nums, int x, int k) {
        int best = Integer.MAX_VALUE;
        for (int start = 0; start < nums.length; start++) {
            int copies = 0;
            for (int end = start; end < nums.length; end++) {   // count the copies of every run again
                if (nums[end] == x) copies++;
                if (copies >= k) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
            }
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }""")

prob(slug="shortest-all-values", stage=2, title="Shortest Stretch Holding Every Kind", difficulty="Medium",
 whats="Shortest Stretch Reaching a Total gave ground on the left as soon as the window was good enough; what counts here is how many KINDS are still missing, which makes it the step before Smallest Covering Window, where the target comes from a separate string.",
 f=fn("shortestAllValues", "int", ("int[]", "nums")),
 statement="""
A collector's album has one sticker per page, and some designs repeat. To show every design that the album contains, the collector wants to photograph the smallest possible run of consecutive pages.

Return the length of the shortest run of pages that contains every design appearing anywhere in the album.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["How many different designs does the run have to show, and how would you find that out?",
        "Walking the right-hand end along, what one number tells you whether the run is good enough yet?",
        "The moment it is good enough, what should you try before moving on?"],
 trigger="“Shortest run containing every kind” → count the kinds first, then squeeze a window holding all of them.",
 examples=[([[1, 2, 1, 3]], 3, "The album shows three designs, and pages 2 to 4 cover all of them."),
           ([[1, 1, 1]], 1, "There is only one design to show."),
           ([[1, 2, 3]], 3, "")],
 tests=[[[1]], [[1, 1]], [[1, 2]], [[1, 2, 3, 1, 2]], [[5, 5, 5, 5]], [[1, 2, 1, 2, 3]]],
 # nearly every design distinct means only the whole album qualifies, so the brute runs to the end each time
 gen=[{"seed": 7241, "count": 1, "args": [arr(200000, 1, 1000000000)]},
      {"seed": 7242, "count": 1, "args": [arr(200000, 1, 100000)]},
      {"seed": 7243, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 7244, "count": 1, "args": [arr(200000, 1, 50)]}],
 cross=[{"seed": 1341, "count": 250, "args": [arrr(1, 12, 1, 5)]},
        {"seed": 1342, "count": 150, "args": [arrr(1, 8, 1, 3)]}],
 ref="""
    public int shortestAllValues(int[] nums) {
        Set<Integer> designs = new HashSet<>();
        for (int x : nums) designs.add(x);
        int need = designs.size();
        Map<Integer, Integer> inWindow = new HashMap<>();
        int left = 0, have = 0, best = Integer.MAX_VALUE;
        for (int r = 0; r < nums.length; r++) {
            if (inWindow.merge(nums[r], 1, Integer::sum) == 1) have++;     // a design new to the window
            while (have == need) {
                best = Math.min(best, r - left + 1);
                int gone = nums[left++];
                if (inWindow.merge(gone, -1, Integer::sum) == 0) have--;
            }
        }
        return best;
    }""",
 brute="""
    public int shortestAllValues(int[] nums) {
        Set<Integer> designs = new HashSet<>();
        for (int x : nums) designs.add(x);
        int need = designs.size(), best = Integer.MAX_VALUE;
        for (int start = 0; start < nums.length; start++) {
            Set<Integer> seen = new HashSet<>();                  // rebuilt for every run
            for (int end = start; end < nums.length; end++) {
                seen.add(nums[end]);
                if (seen.size() == need) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
            }
        }
        return best;
    }""")

prob(slug="rebalance-letters", stage=2, title="Rebalance the Four Letters", difficulty="Medium",
 whats="Smallest Covering Window squeezed a window while it still covered everything needed; here the window is the part you throw away, and it is good enough while every letter LEFT OUTSIDE it appears at most a quarter of the time.",
 f=fn("minRebalance", "int", ("String", "s")),
 statement="""
A tape is printed with the letters `A`, `B`, `C` and `D`, and its length is a multiple of four. The tape is **balanced** when each of the four letters appears exactly a quarter of the time.

You may cut out one run of consecutive characters and reprint it with any letters you like. Return the length of the shortest run that has to be reprinted, or `0` if the tape is already balanced.
""", constraints=["4 <= s.length <= 2 * 10^5", "s.length is a multiple of 4",
                  "s consists of the characters 'A', 'B', 'C' and 'D'"],
 hints=["The part you reprint can be made into anything. So what is the only thing that decides whether a choice works?",
        "Look at the letters left outside the cut. What has to be true of their counts?",
        "As the cut grows on the right, does the outside get easier or harder to satisfy?"],
 trigger="“Replace one stretch to even out the counts” → slide the stretch, testing only what is left outside it.",
 examples=[(["ABCD"], 0, "Each letter already appears once."),
           (["AAAA"], 3, "Reprint three of the four and the tape can be made even."),
           (["AABB"], 2, "Reprinting the middle two leaves one A and one B outside.")],
 tests=[["ABCD"], ["DCBA"], ["AAAA"], ["AABB"], ["AAAABBBBCCCCDDDD"], ["ABCDABCD"]],
 # a tape of one letter is as unbalanced as it gets, so no short cut can ever work
 gen=[{"seed": 7251, "count": 1, "args": [S(200000, "A")]},
      {"seed": 7252, "count": 1, "args": [S(200000, "AB")]},
      {"seed": 7253, "count": 1, "args": [S(200000, "ABCD")]},
      {"seed": 7254, "count": 1, "args": [S(200000, "ABC")]}],
 # fixed lengths that are multiples of four, as the statement promises
 cross=[{"seed": 1351, "count": 100, "args": [S(8, "ABCD")]},
        {"seed": 1352, "count": 80, "args": [S(12, "ABCD")]},
        {"seed": 1353, "count": 80, "args": [S(8, "ABC")]},
        {"seed": 1354, "count": 60, "args": [S(4, "ABCD")]},
        {"seed": 1355, "count": 60, "args": [S(12, "AB")]}],
 ref="""
    public int minRebalance(String s) {
        int n = s.length(), quota = n / 4;
        int[] outside = new int[4];
        for (int i = 0; i < n; i++) outside[s.charAt(i) - 'A']++;
        if (fits(outside, quota)) return 0;
        int left = 0, best = n;
        for (int r = 0; r < n; r++) {
            outside[s.charAt(r) - 'A']--;                     // r joins the part being reprinted
            while (left <= r && fits(outside, quota)) {
                best = Math.min(best, r - left + 1);
                outside[s.charAt(left++) - 'A']++;            // and left goes back outside
            }
        }
        return best;
    }

    private boolean fits(int[] outside, int quota) {
        for (int c : outside) if (c > quota) return false;
        return true;
    }""",
 brute="""
    public int minRebalance(String s) {
        int n = s.length(), quota = n / 4;
        if (outsideFits(s, quota, 0, -1)) return 0;           // nothing reprinted at all
        int best = n;
        for (int start = 0; start < n; start++)
            for (int end = start; end < n; end++)             // re-tally the outside for every cut
                if (outsideFits(s, quota, start, end)) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
        return best;
    }

    private boolean outsideFits(String s, int quota, int start, int end) {
        int[] outside = new int[4];
        for (int i = 0; i < s.length(); i++)
            if (i < start || i > end) outside[s.charAt(i) - 'A']++;
        for (int c : outside) if (c > quota) return false;
        return true;
    }""")

# ============================== Stage 3: counting windows ==============================
prob(slug="count-sum-within", stage=3, title="Stretches Under a Total", difficulty="Easy",
 whats="Stretches With a Small Product with addition in place of multiplication: once a window fits, every stretch that ends where it ends and starts inside it fits too, so r − l + 1 go on the tally at once.",
 f=fn("countSumWithin", "long", ("int[]", "nums"), ("long", "k")),
 statement="""
A warehouse audit looks at every run of consecutive shelves and asks how many of them hold at most `k` items in total. Every shelf holds zero or more items.

Return that count.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9",
                  "0 <= k <= 10^18"],
 hints=["Which earlier rung counts the stretches under a limit when the limit is about a product?",
        "You have the longest window ending at r that fits. How many stretches ending at r does that account for?",
        "Does the left end ever need to go back the way it came?"],
 trigger="“Count stretches under a running total” → slide the window and add r − l + 1 each step.",
 examples=[([[1, 2, 3], 3], 4, "The single 1, 2 and 3, and the pair 1, 2."),
           ([[5], 1], 0, ""),
           ([[0, 0], 0], 3, "")],
 tests=[[[1], 1], [[1], 0], [[0], 0], [[1, 1, 1], 2], [[1000000000], 1000000000], [[1, 2, 3, 4], 100]],
 gen=[{"seed": 7081, "count": 1, "args": [arr(200000, 0, 1000000000), K(1000000000000000000)]},
      {"seed": 7082, "count": 1, "args": [arr(200000, 0, 1000), K(100000000)]},
      {"seed": 7083, "count": 1, "args": [arr(200000, 1, 1000000000), K(0)]},
      {"seed": 7084, "count": 1, "args": [arr(200000, 0, 0), K(0)]}],
 cross=[{"seed": 1181, "count": 100, "args": [arrr(1, 12, 0, 8), K(10)]},
        {"seed": 1182, "count": 100, "args": [arrr(1, 12, 0, 8), K(0)]},
        {"seed": 1183, "count": 80, "args": [arrr(1, 8, 0, 3), K(5)]},
        {"seed": 1184, "count": 60, "args": [arrr(1, 8, 1, 4), K(1000)]}],
 ref="""
    public long countSumWithin(int[] nums, long k) {
        long sum = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > k) sum -= nums[left++];
            total += r - left + 1;                             // every start inside the window works
        }
        return total;
    }""",
 brute="""
    public long countSumWithin(int[] nums, long k) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum <= k) total++;
            }
        }
        return total;
    }""")

prob(slug="count-equal-pairs-windows", stage=3, title="Stretches With Enough Matching Pairs", difficulty="Medium",
 whats="Stretches Holding All Three counted the stretches that already satisfy a condition by extending them to the right; the condition here is a running number of equal pairs, which grows by the tally of x each time another x comes in.",
 f=fn("countWithKEqualPairs", "long", ("int[]", "nums"), ("long", "k")),
 statement="""
A conference seats delegates in a row, each with a country code. A run of consecutive seats is **sociable** when it contains at least `k` pairs of delegates `(i, j)` with `i < j` from the same country.

Return how many runs are sociable.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= k <= 10^18",
                  "1 <= nums[i] <= 10^9"],
 hints=["One more delegate joins the run on the right. How many new same-country pairs does that create?",
        "Once a run is sociable, what is true of every longer run that ends at the same place?",
        "So for each right end, what do you really need — the longest valid run, or the shortest?"],
 trigger="“Count stretches with at least k of something” → find the shortest valid left end and add all the starts before it.",
 examples=[([[1, 1, 1], 2], 1, "Only the whole row holds two matching pairs or more."),
           ([[1, 2, 3], 1], 0, "No two delegates share a country."),
           ([[2, 2], 1], 1, "")],
 tests=[[[1], 0], [[1], 1], [[1, 1], 1], [[1, 1, 1, 1], 3], [[1, 2, 1, 2], 2], [[5, 5, 5], 10]],
 gen=[{"seed": 7091, "count": 1, "args": [arr(200000, 1, 100), K(1000)]},
      {"seed": 7092, "count": 1, "args": [arr(200000, 1, 1000000000), K(1)]},
      {"seed": 7093, "count": 1, "args": [arr(200000, 7, 7), K(1000000000)]},
      {"seed": 7094, "count": 1, "args": [arr(200000, 1, 1000), K(0)]}],
 cross=[{"seed": 1191, "count": 100, "args": [arrr(1, 10, 1, 3), K(2)]},
        {"seed": 1192, "count": 100, "args": [arrr(1, 10, 1, 3), K(0)]},
        {"seed": 1193, "count": 80, "args": [arrr(1, 8, 1, 2), K(1)]},
        {"seed": 1194, "count": 60, "args": [arrr(1, 8, 1, 5), K(4)]}],
 ref="""
    public long countWithKEqualPairs(int[] nums, long k) {
        Map<Integer, Integer> count = new HashMap<>();
        long pairs = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            pairs += count.merge(nums[r], 1, Integer::sum) - 1;    // it pairs with every copy already inside
            while (left <= r && pairs >= k) {                      // shrink to just past the last valid start
                int gone = nums[left++];
                pairs -= count.merge(gone, -1, Integer::sum);
            }
            total += left;                                         // every start before left is sociable
        }
        return total;
    }""",
 brute="""
    public long countWithKEqualPairs(int[] nums, long k) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            Map<Integer, Integer> count = new HashMap<>();          // rebuilt for every run
            long pairs = 0;
            for (int end = start; end < nums.length; end++) {
                pairs += count.merge(nums[end], 1, Integer::sum) - 1;
                if (pairs >= k) total++;
            }
        }
        return total;
    }""")

prob(slug="count-all-distinct", stage=3, title="Stretches With No Repeat", difficulty="Medium",
 whats="Longest Run Without a Repeat kept the length of the best such window; counting them all means adding r − l + 1 at every step instead of keeping a maximum.",
 f=fn("countAllDistinct", "long", ("int[]", "nums")),
 statement="""
A quiz show never asks the same category twice within a round, and a round is any run of consecutive questions from the running order.

Return how many runs of consecutive questions use no category twice.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9"],
 hints=["Which earlier rung already finds the longest such run?",
        "Fix the right-hand end. How many valid runs finish exactly there?",
        "What does the left end have to do when the value you add is already inside?"],
 trigger="“Count stretches with all values different” → the no-repeat window, adding r − l + 1 each step.",
 examples=[([[1, 2, 1]], 5, "Three single questions, and the pairs 1, 2 and 2, 1."),
           ([[1, 1]], 2, ""),
           ([[1, 2, 3]], 6, "")],
 tests=[[[1]], [[1, 1]], [[1, 2, 1, 2]], [[1, 2, 3, 4]], [[7, 7, 7]], [[1, 2, 2, 1]]],
 gen=[{"seed": 7101, "count": 1, "args": [arr(200000, 1, 1000000000)]},
      {"seed": 7102, "count": 1, "args": [arr(200000, 1, 100)]},
      {"seed": 7103, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 7104, "count": 1, "args": [arr(200000, 1, 200000)]}],
 cross=[{"seed": 1201, "count": 250, "args": [arrr(1, 12, 1, 5)]},
        {"seed": 1202, "count": 150, "args": [arrr(1, 8, 1, 3)]}],
 ref="""
    public long countAllDistinct(int[] nums) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        long total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            Integer seen = lastAt.get(nums[r]);
            if (seen != null && seen >= left) left = seen + 1;   // step past the earlier copy
            lastAt.put(nums[r], r);
            total += r - left + 1;
        }
        return total;
    }""",
 brute="""
    public long countAllDistinct(int[] nums) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            Set<Integer> seen = new HashSet<>();
            for (int end = start; end < nums.length; end++) {
                if (!seen.add(nums[end])) break;
                total++;
            }
        }
        return total;
    }""")

# ============================== Stage 4: exactly K = atMost(K) - atMost(K-1) ==============================
prob(slug="count-sum-between", stage=4, title="Stretches Totalling Inside a Band", difficulty="Medium",
 whats="Stretches Totalling Exactly the Goal got its answer as one at-most count minus another; the same subtraction delivers a whole band of totals rather than a single one.",
 f=fn("countSumBetween", "long", ("int[]", "nums"), ("long", "lo"), ("long", "hi")),
 statement="""
A freight planner looks at runs of consecutive pallets and wants the runs whose total weight falls inside an allowed band, both ends included. Every pallet weighs zero or more.

Return how many runs total at least `lo` and at most `hi`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9",
                  "0 <= lo <= hi <= 10^18"],
 hints=["Counting the runs at most some limit is an earlier rung. Can you get this from two of those?",
        "Which two limits, and what do you do with the two counts?",
        "What should the second limit be so that nothing is counted twice or missed?"],
 trigger="“Count stretches with a total inside a band” → at-most(hi) minus at-most(lo − 1).",
 examples=[([[1, 2, 3], 3, 4], 2, "The single 3 and the pair 1, 2 both total 3."),
           ([[1, 1, 1], 2, 2], 2, "Two neighbouring pairs total 2 each."),
           ([[5], 0, 1], 0, "")],
 tests=[[[1], 1, 1], [[1], 2, 3], [[0], 0, 0], [[1, 2], 0, 100], [[1000000000], 1000000000, 1000000000],
        [[1, 1, 1, 1], 2, 3]],
 gen=[{"seed": 7111, "count": 1, "args": [arr(200000, 0, 1000000000), K(0), K(1000000000000000000)]},
      {"seed": 7112, "count": 1, "args": [arr(200000, 0, 1000), K(1000000), K(2000000)]},
      {"seed": 7113, "count": 1, "args": [arr(200000, 1, 1000000000), K(0), K(0)]},
      {"seed": 7114, "count": 1, "args": [arr(200000, 0, 0), K(0), K(0)]}],
 cross=[{"seed": 1211, "count": 100, "args": [arrr(1, 12, 0, 8), K(3), K(10)]},
        {"seed": 1212, "count": 100, "args": [arrr(1, 12, 0, 8), K(0), K(0)]},
        {"seed": 1213, "count": 80, "args": [arrr(1, 8, 0, 3), K(2), K(4)]},
        {"seed": 1214, "count": 60, "args": [arrr(1, 8, 1, 4), K(5), K(1000)]}],
 ref="""
    public long countSumBetween(int[] nums, long lo, long hi) {
        return atMost(nums, hi) - atMost(nums, lo - 1);
    }

    private long atMost(int[] nums, long limit) {
        if (limit < 0) return 0;
        long sum = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > limit) sum -= nums[left++];
            total += r - left + 1;
        }
        return total;
    }""",
 brute="""
    public long countSumBetween(int[] nums, long lo, long hi) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum >= lo && sum <= hi) total++;
            }
        }
        return total;
    }""")

prob(slug="bounded-maximum", stage=4, title="Stretches Whose Largest Value Fits a Band", difficulty="Medium",
 whats="Stretches With Exactly k Odd Numbers took one at-most count away from another; here “largest value at most t” needs no window at all — it is just a run of small enough values — and the band is that same subtraction.",
 f=fn("countBoundedMax", "long", ("int[]", "nums"), ("int", "lo"), ("int", "hi")),
 statement="""
A quality inspector looks at runs of consecutive readings and keeps the runs whose **largest** reading falls inside an allowed band, both ends included.

Return how many runs have a largest reading of at least `lo` and at most `hi`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "-10^9 <= lo <= hi <= 10^9"],
 hints=["Start with an easier question: how many runs have every reading at most some limit?",
        "Those runs sit inside unbroken stretches of small enough readings. How many runs does a stretch of length L contain?",
        "Now how do you get from “at most” to “inside a band”?"],
 trigger="“Largest value inside a band” → count(max ≤ hi) − count(max ≤ lo − 1), each being runs of allowed values.",
 examples=[([[2, 1, 4, 3], 2, 3], 3, "The single 2, the single 3, and the pair 2, 1."),
           ([[1, 1, 1], 1, 1], 6, "Every run has 1 as its largest reading."),
           ([[5], 1, 2], 0, "")],
 tests=[[[1], 1, 1], [[1], 2, 3], [[0, 0], 0, 0], [[1, 2, 3], 1, 3], [[-5, -5], -5, -5], [[10, 1, 10], 1, 1]],
 gen=[{"seed": 7121, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(-500000000), K(500000000)]},
      {"seed": 7122, "count": 1, "args": [arr(200000, 1, 10), K(3), K(7)]},
      {"seed": 7123, "count": 1, "args": [arr(200000, 1, 1), K(1), K(1)]},
      {"seed": 7124, "count": 1, "args": [arr(200000, 1, 1000000000), K(-1000000000), K(-1)]}],
 cross=[{"seed": 1221, "count": 100, "args": [arrr(1, 12, 1, 6), K(2), K(4)]},
        {"seed": 1222, "count": 100, "args": [arrr(1, 12, -4, 4), K(0), K(0)]},
        {"seed": 1223, "count": 80, "args": [arrr(1, 8, 1, 3), K(1), K(3)]},
        {"seed": 1224, "count": 60, "args": [arrr(1, 8, -3, 3), K(-3), K(-1)]}],
 ref="""
    public long countBoundedMax(int[] nums, int lo, int hi) {
        return atMost(nums, hi) - atMost(nums, (long) lo - 1);
    }

    private long atMost(int[] nums, long limit) {
        long total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;                    // an unbroken stretch of allowed readings
            total += run;                                       // every run ending here sits inside it
        }
        return total;
    }""",
 brute="""
    public long countBoundedMax(int[] nums, int lo, int hi) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            int largest = Integer.MIN_VALUE;
            for (int end = start; end < nums.length; end++) {
                largest = Math.max(largest, nums[end]);
                if (largest >= lo && largest <= hi) total++;
            }
        }
        return total;
    }""")

prob(slug="exactly-k-letters", stage=4, title="Substrings With Exactly k Letters", difficulty="Medium",
 whats="Stretches With Exactly k Different Values on a string rather than an array: the same at-most minus at-most, with a 26-slot tally standing in for the map.",
 f=fn("countExactlyKLetters", "long", ("String", "s"), ("int", "k")),
 statement="""
A typesetter studies a line of lowercase text and counts the runs of consecutive characters that use **exactly** `k` different letters.

Return that count.
""", constraints=["1 <= s.length <= 2 * 10^5", "1 <= k <= 26",
                  "s consists of lowercase English letters"],
 hints=["“Exactly k” is awkward. Which nearby question is much easier to answer with one window?",
        "If you could count the runs using at most k letters, how would you get to exactly k?",
        "How many slots does the tally need, whatever the text is?"],
 trigger="“Exactly k distinct” → at-most(k) minus at-most(k − 1).",
 examples=[(["abc", 2], 2, "The runs ab and bc."),
           (["aaa", 1], 6, "Every run uses only a."),
           (["ab", 3], 0, "")],
 tests=[["a", 1], ["a", 2], ["ab", 1], ["aabb", 2], ["abcabc", 3], ["zz", 1]],
 gen=[{"seed": 7131, "count": 1, "args": [S(200000, WIDE), K(13)]},
      {"seed": 7132, "count": 1, "args": [S(200000, "abc"), K(2)]},
      {"seed": 7133, "count": 1, "args": [S(200000, WIDE), K(1)]},
      {"seed": 7134, "count": 1, "args": [S(200000, "a"), K(1)]}],
 cross=[{"seed": 1231, "count": 250, "args": [Sr(1, 12, "abcd"), I(1, 5)]},
        {"seed": 1232, "count": 150, "args": [Sr(1, 8, "abc"), I(1, 3)]}],
 ref="""
    public long countExactlyKLetters(String s, int k) {
        return atMost(s, k) - atMost(s, k - 1);
    }

    private long atMost(String s, int k) {
        if (k <= 0) return 0;
        int[] count = new int[26];
        int kinds = 0, left = 0;
        long total = 0;
        for (int r = 0; r < s.length(); r++) {
            if (count[s.charAt(r) - 'a']++ == 0) kinds++;
            while (kinds > k)
                if (--count[s.charAt(left++) - 'a'] == 0) kinds--;
            total += r - left + 1;
        }
        return total;
    }""",
 brute="""
    public long countExactlyKLetters(String s, int k) {
        long total = 0;
        for (int start = 0; start < s.length(); start++) {
            Set<Character> kinds = new HashSet<>();
            for (int end = start; end < s.length(); end++) {
                kinds.add(s.charAt(end));
                if (kinds.size() == k) total++;
            }
        }
        return total;
    }""")

# ============================== Stage 5: window + extra structure ==============================
prob(slug="first-negative-each-window", stage=5, title="First Debit in Every Window", difficulty="Easy",
 whats="Vowels in a Window slid a fixed window carrying one number; this one carries a QUEUE of indexes instead — and it is the step before Maximum of Every Window, where the queue also has to be pruned from the back.",
 f=fn("firstNegative", "int[]", ("int[]", "nums"), ("int", "k")),
 statement="""
A ledger lists daily balances, credits as positive numbers and debits as negative ones. An auditor reads it in windows of `k` consecutive days and wants, for each window, the earliest debit in it.

Return an array with one entry per window of length `k`: the first negative value in that window, or `0` if the window holds none.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Only some of the days matter for this question. Which ones?",
        "If you keep those days in the order they arrive, which end do you read the answer from?",
        "A day eventually falls out of the window. Which end of your queue does it leave by?"],
 trigger="“First item of a kind in every window” → a queue of their indexes, dropped from the front as they expire.",
 examples=[([[1, -2, 3, -4], 2], [-2, -2, -4], "The middle window still starts with the −2."),
           ([[1, 2, 3], 2], [0, 0], "Neither window holds a debit."),
           ([[-1], 1], [-1], "")],
 tests=[[[1], 1], [[-1], 1], [[1, 2], 2], [[-1, -2], 1], [[0, -1, 0], 2], [[-5, 1, 1, 1, -5], 3]],
 gen=[{"seed": 7141, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(100000)]},
      {"seed": 7142, "count": 1, "args": [arr(200000, 1, 1000000000), K(100000)]},
      {"seed": 7143, "count": 1, "args": [arr(200000, -1000000000, -1), K(100000)]},
      {"seed": 7144, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(1)]}],
 cross=[{"seed": 1241, "count": 250, "args": [arr(10, -5, 5), I(1, 10)]},
        {"seed": 1242, "count": 150, "args": [arr(6, -3, 3), I(1, 6)]},
        {"seed": 1243, "count": 60, "args": [arr(1, -2, 2), K(1)]}],
 ref="""
    public int[] firstNegative(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        Deque<Integer> debits = new ArrayDeque<>();            // indexes of debits, oldest at the front
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] < 0) debits.addLast(r);
            while (!debits.isEmpty() && debits.peekFirst() <= r - k) debits.pollFirst();
            if (r >= k - 1) out[r - k + 1] = debits.isEmpty() ? 0 : nums[debits.peekFirst()];
        }
        return out;
    }""",
 brute="""
    public int[] firstNegative(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start + k <= nums.length; start++)  // search each window from the beginning again
            for (int t = 0; t < k; t++)
                if (nums[start + t] < 0) {
                    out[start] = nums[start + t];
                    break;
                }
        return out;
    }""")

prob(slug="window-range-sum", stage=5, title="Total Spread of Every Window", difficulty="Medium",
 whats="Maximum of Every Window run twice at once: one decreasing deque for the largest value and one increasing deque for the smallest, with the gap between them added up.",
 f=fn("sumOfWindowRanges", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A climate record holds one temperature per day. For every window of `k` consecutive days, its **spread** is the highest reading minus the lowest.

Return the total of the spreads of all such windows.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Which earlier rung gives you the largest value of every window in one pass?",
        "What would you change about it to get the smallest value instead?",
        "Can both run over the same pass, or do they need separate ones?"],
 trigger="“Spread of every fixed window” → a decreasing deque and an increasing one, side by side.",
 examples=[([[1, 3, 2], 2], 3, "The two windows spread 2 and 1."),
           ([[5, 5, 5], 2], 0, "Every window is flat."),
           ([[1], 1], 0, "")],
 tests=[[[1], 1], [[1, 2], 2], [[1, 2], 1], [[5, 1, 5], 2], [[1, 2, 3, 4], 4], [[0, 0, 0, 0], 2]],
 gen=[{"seed": 7151, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(100000)]},
      {"seed": 7152, "count": 1, "args": [arr(200000, 1, 1000000000, sorted=True), K(100000)]},
      {"seed": 7153, "count": 1, "args": [arr(200000, 7, 7), K(100000)]},
      {"seed": 7154, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(2)]}],
 cross=[{"seed": 1251, "count": 250, "args": [arr(10, -9, 9), I(1, 10)]},
        {"seed": 1252, "count": 150, "args": [arr(6, -4, 4), I(1, 6)]},
        {"seed": 1253, "count": 60, "args": [arr(1, -3, 3), K(1)]}],
 ref="""
    public long sumOfWindowRanges(int[] nums, int k) {
        Deque<Integer> high = new ArrayDeque<>(), low = new ArrayDeque<>();
        long total = 0;
        for (int r = 0; r < nums.length; r++) {
            while (!high.isEmpty() && nums[high.peekLast()] <= nums[r]) high.pollLast();
            high.addLast(r);
            while (!low.isEmpty() && nums[low.peekLast()] >= nums[r]) low.pollLast();
            low.addLast(r);
            while (high.peekFirst() <= r - k) high.pollFirst();      // drop what has left the window
            while (low.peekFirst() <= r - k) low.pollFirst();
            if (r >= k - 1) total += (long) nums[high.peekFirst()] - nums[low.peekFirst()];
        }
        return total;
    }""",
 brute="""
    public long sumOfWindowRanges(int[] nums, int k) {
        long total = 0;
        for (int start = 0; start + k <= nums.length; start++) {     // measure each window from scratch
            int high = nums[start], low = nums[start];
            for (int t = 0; t < k; t++) {
                high = Math.max(high, nums[start + t]);
                low = Math.min(low, nums[start + t]);
            }
            total += (long) high - low;
        }
        return total;
    }""")

prob(slug="count-steady-windows", stage=5, title="Count the Steady Stretches", difficulty="Medium",
 whats="Longest Steady Stretch kept the length of the best window whose spread stayed inside the limit; counting them all means adding r − l + 1 at every step instead.",
 f=fn("countSteady", "long", ("int[]", "nums"), ("int", "limit")),
 statement="""
A kiln log records one temperature per minute. A run of consecutive minutes is **steady** when its highest and lowest readings differ by at most `limit`.

Return how many runs are steady.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= limit <= 10^9",
                  "-10^9 <= nums[i] <= 10^9"],
 hints=["Which earlier rung already keeps a window whose spread stays inside a limit?",
        "Fix the right-hand end of the run. How many steady runs finish exactly there?",
        "Why is every shorter run ending there steady as well?"],
 trigger="“Count stretches whose spread fits a limit” → the two deques of the longest version, adding r − l + 1.",
 examples=[([[1, 2, 3], 1], 5, "Three single minutes and the two neighbouring pairs."),
           ([[1, 5], 1], 2, ""),
           ([[2, 2, 2], 0], 6, "")],
 tests=[[[1], 0], [[1, 2], 0], [[1, 2], 1], [[5, 5, 5, 5], 0], [[1, 3, 5], 10], [[10, 9, 8, 7], 1]],
 gen=[{"seed": 7161, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(1000000000)]},
      {"seed": 7162, "count": 1, "args": [arr(200000, 1, 100), K(5)]},
      {"seed": 7163, "count": 1, "args": [arr(200000, 7, 7), K(0)]},
      {"seed": 7164, "count": 1, "args": [arr(200000, 1, 1000000), K(0)]}],
 cross=[{"seed": 1261, "count": 250, "args": [arrr(1, 12, 1, 8), I(0, 6)]},
        {"seed": 1262, "count": 150, "args": [arrr(1, 8, -4, 4), I(0, 4)]}],
 ref="""
    public long countSteady(int[] nums, int limit) {
        Deque<Integer> high = new ArrayDeque<>(), low = new ArrayDeque<>();
        long total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            while (!high.isEmpty() && nums[high.peekLast()] <= nums[r]) high.pollLast();
            high.addLast(r);
            while (!low.isEmpty() && nums[low.peekLast()] >= nums[r]) low.pollLast();
            low.addLast(r);
            while (nums[high.peekFirst()] - (long) nums[low.peekFirst()] > limit) {
                if (high.peekFirst() == left) high.pollFirst();     // the value leaving was the extreme
                if (low.peekFirst() == left) low.pollFirst();
                left++;
            }
            total += r - left + 1;
        }
        return total;
    }""",
 brute="""
    public long countSteady(int[] nums, int limit) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            int high = nums[start], low = nums[start];
            for (int end = start; end < nums.length; end++) {
                high = Math.max(high, nums[end]);
                low = Math.min(low, nums[end]);
                if ((long) high - low <= limit) total++;
                else break;
            }
        }
        return total;
    }""")

prob(slug="jump-best-score", stage=5, title="Best Score Across the Jumps", difficulty="Medium",
 whats="Maximum of Every Window used on numbers that do not exist yet: the best score for a square needs the largest of the k scores before it, so the deque slides over the answers as they are worked out.",
 f=fn("bestJumpScore", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A board game has squares in a line, each worth some number of points, which may be negative. A counter starts on the first square, must finish on the last, and each move may carry it forward between `1` and `k` squares.

Return the largest total the counter can collect, counting the first and last squares.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= k <= nums.length",
                  "-10^9 <= nums[i] <= 10^9"],
 hints=["Think about the best score for reaching one particular square. What does it depend on?",
        "That makes it the best of a handful of earlier answers. How many, and where are they?",
        "Which earlier rung finds the largest value in a sliding block in one pass?"],
 trigger="“Best path with a bounded jump” → the window-maximum deque, sliding over the answers themselves.",
 examples=[([[1, -1, 5], 2], 6, "Jump straight from the first square to the last, missing the −1."),
           ([[1, 2, 3], 1], 6, "With single steps every square has to be visited."),
           ([[7], 1], 7, "")],
 tests=[[[1], 1], [[1, 2], 1], [[1, 2], 2], [[-1, -2, -3], 2], [[5, -10, 5], 2], [[1, 1, 1, 1], 3]],
 gen=[{"seed": 7171, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(100000)]},
      {"seed": 7172, "count": 1, "args": [arr(200000, -1000000000, -1), K(100000)]},
      {"seed": 7173, "count": 1, "args": [arr(200000, 1, 1000000000), K(1)]},
      {"seed": 7174, "count": 1, "args": [arr(200000, -1000, 1000), K(199999)]}],
 cross=[{"seed": 1271, "count": 250, "args": [arr(10, -9, 9), I(1, 10)]},
        {"seed": 1272, "count": 150, "args": [arr(6, -4, 4), I(1, 6)]},
        {"seed": 1273, "count": 60, "args": [arr(1, -5, 5), K(1)]}],
 ref="""
    public long bestJumpScore(int[] nums, int k) {
        int n = nums.length;
        long[] best = new long[n];
        Deque<Integer> window = new ArrayDeque<>();            // indexes, their best scores decreasing
        best[0] = nums[0];
        window.addLast(0);
        for (int i = 1; i < n; i++) {
            while (window.peekFirst() < i - k) window.pollFirst();
            best[i] = nums[i] + best[window.peekFirst()];      // the best square you could have jumped from
            while (!window.isEmpty() && best[window.peekLast()] <= best[i]) window.pollLast();
            window.addLast(i);
        }
        return best[n - 1];
    }""",
 brute="""
    public long bestJumpScore(int[] nums, int k) {
        int n = nums.length;
        long[] best = new long[n];
        best[0] = nums[0];
        for (int i = 1; i < n; i++) {                          // look back over every square you could come from
            long from = Long.MIN_VALUE;
            for (int j = Math.max(0, i - k); j < i; j++) from = Math.max(from, best[j]);
            best[i] = nums[i] + from;
        }
        return best[n - 1];
    }""")

# ============================== Stage 6: mixed review ==============================
prob(slug="smallest-spread-k", stage=6, title="Closest k Scores", difficulty="Easy",
 whats="Mixed review: sorting first turns this into Best Average Window's fixed slide — once the values are in order, the k that belong together are k in a row.",
 f=fn("smallestSpread", "int", ("int[]", "scores"), ("int", "k")),
 statement="""
A selector must pick `k` competitors out of a field and wants them as evenly matched as possible, which here means the gap between the highest and the lowest score of the chosen `k` should be as small as it can be.

Return that smallest possible gap.
""", constraints=["1 <= k <= scores.length <= 2 * 10^5", "0 <= scores[i] <= 10^9"],
 hints=["Does it matter which order the scores arrive in?",
        "Once the scores are in order, what can you say about the k that end up chosen?",
        "So how many groups of k do you actually have to compare?"],
 trigger="“Pick k to minimise the spread” → sort, then slide a window of k and watch its two ends.",
 examples=[([[1, 5, 3, 9], 2], 2, "In order they read 1, 3, 5, 9, and the closest neighbours are two apart."),
           ([[4], 1], 0, "A single score spans nothing."),
           ([[1, 1, 1], 3], 0, "")],
 tests=[[[1], 1], [[1, 2], 2], [[5, 5], 2], [[1, 10, 20], 2], [[0, 1000000000], 2], [[3, 1, 2], 2]],
 gen=[{"seed": 7181, "count": 1, "args": [arr(200000, 0, 1000000000), K(100000)]},
      {"seed": 7182, "count": 1, "args": [arr(200000, 0, 100), K(100000)]},
      {"seed": 7183, "count": 1, "args": [arr(200000, 0, 1000000000), K(1)]},
      {"seed": 7184, "count": 1, "args": [arr(200000, 7, 7), K(200000)]}],
 cross=[{"seed": 1281, "count": 250, "args": [arr(10, 0, 12), I(1, 10)]},
        {"seed": 1282, "count": 150, "args": [arr(6, 0, 6), I(1, 6)]},
        {"seed": 1283, "count": 60, "args": [arr(1, 0, 5), K(1)]}],
 ref="""
    public int smallestSpread(int[] scores, int k) {
        Arrays.sort(scores);
        int best = Integer.MAX_VALUE;
        for (int start = 0; start + k <= scores.length; start++)   // the two ends are the whole story
            best = Math.min(best, scores[start + k - 1] - scores[start]);
        return best;
    }""",
 brute="""
    public int smallestSpread(int[] scores, int k) {
        Integer[] order = new Integer[scores.length];              // a different sort, over boxed values
        for (int i = 0; i < scores.length; i++) order[i] = scores[i];
        Arrays.sort(order, Comparator.naturalOrder());
        int best = Integer.MAX_VALUE;
        for (int start = 0; start + k <= order.length; start++)
            best = Math.min(best, order[start + k - 1] - order[start]);
        return best;
    }""")

prob(slug="centered-averages", stage=6, title="Averages Around Each Point", difficulty="Medium",
 whats="Mixed review: Best Average Window's fixed slide with the window centred on each position rather than starting there, and a −1 wherever it would hang off the end.",
 f=fn("centeredAverages", "int[]", ("int[]", "nums"), ("int", "r")),
 statement="""
A weather service smooths a row of readings: the value reported at a position is the average of that reading together with the `r` readings on each side, rounded **down** to a whole number.

Return an array with one entry per position: that average, or `-1` when the range of `r` either side would run off the end of the row.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= r <= 10^5",
                  "0 <= nums[i] <= 10^5",
                  "the totals can exceed a 32-bit integer, so use 64-bit arithmetic"],
 hints=["How many readings go into one reported value, and does that count change as you move along?",
        "Which positions can be reported on at all?",
        "Moving one step to the right, how much of the total has to be recomputed?"],
 trigger="“Average of a fixed radius around each position” → one fixed window slid along, writing to its middle.",
 examples=[([[1, 2, 3, 4, 5], 1], [-1, 2, 3, 4, -1], "The three middle positions average their neighbours; the two ends have no room."),
           ([[1, 2, 3], 0], [1, 2, 3], "A radius of nothing is just the reading itself."),
           ([[1, 2], 1], [-1, -1], "The window never fits.")],
 tests=[[[1], 0], [[1], 1], [[1, 2, 3], 1], [[0, 0, 0, 0, 0], 2], [[100000, 100000, 100000], 1],
        [[1, 2, 3, 4], 0]],
 gen=[{"seed": 7191, "count": 1, "args": [arr(200000, 0, 100000), K(50000)]},
      {"seed": 7192, "count": 1, "args": [arr(200000, 0, 100000), K(0)]},
      {"seed": 7193, "count": 1, "args": [arr(200000, 0, 100000), K(100000)]},
      {"seed": 7194, "count": 1, "args": [arr(200000, 7, 7), K(99999)]}],
 cross=[{"seed": 1291, "count": 250, "args": [arrr(1, 12, 0, 20), I(0, 6)]},
        {"seed": 1292, "count": 150, "args": [arrr(1, 8, 0, 9), I(0, 4)]}],
 ref="""
    public int[] centeredAverages(int[] nums, int r) {
        int n = nums.length, size = 2 * r + 1;
        int[] out = new int[n];
        Arrays.fill(out, -1);
        if (size > n) return out;
        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            if (i >= size) sum -= nums[i - size];
            if (i >= size - 1) out[i - r] = (int) (sum / size);    // the middle of the window just completed
        }
        return out;
    }""",
 brute="""
    public int[] centeredAverages(int[] nums, int r) {
        int n = nums.length;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {                              // add the whole range up again each time
            if (i - r < 0 || i + r >= n) {
                out[i] = -1;
                continue;
            }
            long sum = 0;
            for (int j = i - r; j <= i + r; j++) sum += nums[j];
            out[i] = (int) (sum / (2L * r + 1));
        }
        return out;
    }""")

prob(slug="zigzag-stretch", stage=6, title="Longest Zigzag", difficulty="Medium",
 whats="Mixed review: Longest Steady Stretch grew a window under a rule about its contents; this rule looks only at each new neighbouring pair, so the stretch restarts the moment the alternation breaks.",
 f=fn("longestZigzag", "int", ("int[]", "nums")),
 statement="""
A share price is recorded once a day. A run of consecutive days **zigzags** when each day's move strictly reverses the one before it: up, down, up, … or down, up, down, …

Return the number of days in the longest zigzagging run. A single day counts as a run of `1`, and two equal readings side by side break any run.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Compare each day with the one before it. How many different answers are there?",
        "When can a day carry on the run that ended yesterday, and when does it start a new one?",
        "What should happen when two neighbouring readings are equal?"],
 trigger="“Longest alternating run” → compare each neighbouring pair with the previous pair, restarting on a break.",
 examples=[([[1, 2, 1, 2]], 4, "Up, down, up — the alternation never breaks."),
           ([[1, 1, 1]], 1, "Equal neighbours break every run, so nothing beats a single day."),
           ([[1, 2, 3]], 2, "")],
 tests=[[[1]], [[1, 2]], [[2, 1]], [[1, 1]], [[1, 3, 2, 4, 3]], [[5, 5, 4, 5]]],
 gen=[{"seed": 7201, "count": 1, "args": [arr(200000, 1, 2)]},
      {"seed": 7202, "count": 1, "args": [arr(200000, -1000000000, 1000000000)]},
      {"seed": 7203, "count": 1, "args": [arr(200000, 1, 1)]},
      {"seed": 7204, "count": 1, "args": [arr(200000, 1, 3)]}],
 cross=[{"seed": 1301, "count": 250, "args": [arrr(1, 12, 1, 3)]},
        {"seed": 1302, "count": 150, "args": [arrr(1, 8, 1, 2)]}],
 ref="""
    public int longestZigzag(int[] nums) {
        int n = nums.length, best = 1, run = 1;
        for (int i = 1; i < n; i++) {
            int now = Integer.compare(nums[i], nums[i - 1]);
            if (now == 0) run = 1;                                  // equal neighbours break it outright
            else if (i >= 2 && Integer.compare(nums[i - 1], nums[i - 2]) == -now) run++;
            else run = 2;                                            // a fresh pair is a run of two
            best = Math.max(best, run);
        }
        return best;
    }""",
 brute="""
    public int longestZigzag(int[] nums) {
        int best = 1;
        for (int start = 0; start < nums.length; start++)            // test every run for the zigzag shape
            for (int end = start; end < nums.length; end++)
                if (zigzags(nums, start, end)) best = Math.max(best, end - start + 1);
        return best;
    }

    private boolean zigzags(int[] nums, int start, int end) {
        for (int i = start + 1; i <= end; i++) {
            if (nums[i] == nums[i - 1]) return false;
            if (i >= start + 2 && Integer.compare(nums[i], nums[i - 1])
                    == Integer.compare(nums[i - 1], nums[i - 2])) return false;
        }
        return true;
    }""")

prob(slug="two-best-windows", stage=6, title="The Best Two Windows", difficulty="Medium",
 whats="Mixed review: Best Average Window's fixed slide run once, while also remembering the best window that finished before the one you are looking at began.",
 f=fn("bestTwoWindows", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A broadcaster must buy two advertising blocks of exactly `k` consecutive slots each, and the two blocks may not share a slot. Each slot has an audience figure, which may be negative where the slot costs more than it earns.

Return the largest combined audience the two blocks can reach.
""", constraints=["2 <= nums.length <= 2 * 10^5", "1 <= k", "2 * k <= nums.length",
                  "-10^9 <= nums[i] <= 10^9"],
 hints=["First, how would you get the figure for every single block of k slots?",
        "Now fix the later of the two blocks. What do you need to know about everything before it?",
        "Can that fact be kept up to date as you move the later block along?"],
 trigger="“Two non-overlapping fixed windows” → slide once, keeping the best window that ended before this one started.",
 examples=[([[1, 2, 3, 4], 1], 7, "The two largest slots, taken separately."),
           ([[1, 1, 1, 1], 2], 4, ""),
           ([[-1, -2, -3, -4], 2], -10, "Everything loses money, so take the least bad pair.")],
 tests=[[[1, 1], 1], [[1, 2], 1], [[0, 0, 0, 0], 2], [[5, 1, 1, 5], 1], [[1, 2, 3, 4, 5, 6], 3],
        [[-1, -1], 1]],
 gen=[{"seed": 7211, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(100000)]},
      {"seed": 7212, "count": 1, "args": [arr(200000, -1000000000, 1000000000), K(1)]},
      {"seed": 7213, "count": 1, "args": [arr(200000, -1000000000, -1), K(50000)]},
      {"seed": 7214, "count": 1, "args": [arr(200000, 7, 7), K(99999)]}],
 # fixed lengths with k at most half, so 2 * k <= nums.length always holds
 cross=[{"seed": 1311, "count": 250, "args": [arr(10, -9, 9), I(1, 5)]},
        {"seed": 1312, "count": 150, "args": [arr(6, -4, 4), I(1, 3)]},
        {"seed": 1313, "count": 60, "args": [arr(2, -5, 5), K(1)]}],
 ref="""
    public long bestTwoWindows(int[] nums, int k) {
        int n = nums.length;
        long[] block = new long[n - k + 1];
        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) block[i - k + 1] = sum;
        }
        long bestEarlier = Long.MIN_VALUE, best = Long.MIN_VALUE;
        for (int start = k; start < block.length; start++) {
            bestEarlier = Math.max(bestEarlier, block[start - k]);   // any block finishing before this one starts
            best = Math.max(best, bestEarlier + block[start]);
        }
        return best;
    }""",
 brute="""
    public long bestTwoWindows(int[] nums, int k) {
        int n = nums.length;
        long[] block = new long[n - k + 1];
        for (int start = 0; start + k <= n; start++) {               // total each block the long way
            long sum = 0;
            for (int t = 0; t < k; t++) sum += nums[start + t];
            block[start] = sum;
        }
        long best = Long.MIN_VALUE;
        for (int i = 0; i < block.length; i++)                       // then try every pair of blocks
            for (int j = i + k; j < block.length; j++)
                best = Math.max(best, block[i] + block[j]);
        return best;
    }""")


# ---------------------------------------------------------------- writing and renumbering
# Matched and rewritten on BYTES: the existing problem.json files use CRLF, and a text-mode round trip
# would quietly rewrite every line ending in the file instead of just this one number.
ORDER_LINE = re.compile(rb'^( "order": )\d+(,\r?)$', re.M)

def write_new(d, p, order):
    meta = {"slug": p["slug"], "topic": "sliding-window", "stage": p["stage"], "order": order,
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
