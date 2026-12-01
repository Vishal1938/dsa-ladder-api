"""Authoring source for the Sliding Window problem book.
Run:  python3 tools/book_sliding_window.py   -> writes problems/sliding-window/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs,
and `JudgeCli judge <slug> submit < Brute.java` must *reject* the brute force, so the intended idea is really required.
The big generated tests use n = 2 * 10^5 with windows around n / 2, which is what makes an O(n*k) or O(n^2) scan time out.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "sliding-window")
P = []

def prob(**k):
    P.append(k)

def fn(name, returns, *params):
    return {"name": name, "returns": returns, "params": [{"name": n, "type": t} for t, n in params]}

def arr(n, lo, hi):
    return {"kind": "intArray", "n": n, "min": lo, "max": hi}

def arrr(nmin, nmax, lo, hi):
    return {"kind": "intArray", "nMin": nmin, "nMax": nmax, "min": lo, "max": hi}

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

def choice(n, values):
    return {"kind": "choiceArray", "n": n, "values": values}

def choice_r(nmin, nmax, values):
    return {"kind": "choiceArray", "nMin": nmin, "nMax": nmax, "values": values}

LOWER = "abcdefghijklmnopqrstuvwxyz"

# ============================== Stage 1: fixed-size window ==============================
prob(slug="best-average-window", stage=0, title="Best Average Window", difficulty="Easy",
 whats="Slide a window of size k: add the entering value and subtract the leaving one, never re-adding the whole window.",
 f=fn("maxAverage", "double", ("int[]", "nums"), ("int", "k")),
 compare="FLOAT",
 statement="""
A cyclist's power meter records one reading per second. The coach wants the best average power the rider held over any `k` seconds in a row.

Return the largest average of `k` consecutive values of `nums`.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4",
                  "an answer within 10^-5 of the true value is accepted"],
 hints=["Adding up each window from scratch costs k additions. How much of one window is still inside the next one?",
        "Exactly one reading leaves and one enters on every slide. What does that do to the total?",
        "Do you have to divide at every step to know which window is best?"],
 trigger="“Average or sum of every window of length k” → slide the window, adding the value that enters and subtracting the one that leaves.",
 examples=[([[4,2,8,6],2],7.0,"The best pair is 8 and 6, averaging 7."),
           ([[1,2],2],1.5,"There is only one window: (1 + 2) / 2."),
           ([[-3,-1,-7],1],-1.0,"With k = 1 the answer is just the largest reading.")],
 tests=[[[1],1],[[0,0],1],[[-10000,-10000],2],[[10000,-10000],2],[[3,1,4,1,5],5],[[1,2,3],1]],
 gen=[{"seed":1101,"count":2,"args":[arr(200000,-10000,10000),I(90000,110000)]},
      {"seed":1102,"count":1,"args":[arr(200000,-10000,10000),K(100000)]},
      {"seed":1103,"count":1,"args":[arr(200000,-10000,10000),K(1)]}],
 cross=[{"seed":101,"count":150,"args":[arr(8,-9,9),I(1,8)]},
        {"seed":102,"count":150,"args":[arr(5,-4,4),I(1,5)]},
        {"seed":103,"count":100,"args":[arr(1,-3,3),K(1)]}],
 ref="""
    public double maxAverage(int[] nums, int k) {
        long sum = 0;
        for (int i = 0; i < k; i++) sum += nums[i];
        long best = sum;
        for (int r = k; r < nums.length; r++) {
            sum += nums[r] - nums[r - k];           // one value in, one value out
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }""",
 brute="""
    public double maxAverage(int[] nums, int k) {
        long best = Long.MIN_VALUE;
        for (int i = 0; i + k <= nums.length; i++) {
            long sum = 0;
            for (int j = i; j < i + k; j++) sum += nums[j];
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }""")

prob(slug="vowel-window", stage=0, title="Vowels in a Window", difficulty="Easy",
 whats="The same slide, except the window carries a count of the vowels inside it instead of a sum.",
 f=fn("maxVowels", "int", ("String", "s"), ("int", "k")),
 statement="""
A typesetter is looking for the most vowel-heavy stretch of a text, because those stretches hyphenate badly.

Return the largest number of vowels (`a`, `e`, `i`, `o`, `u`) in any `k` consecutive characters of `s`.
""", constraints=["1 <= k <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["How does the vowel count of a window change when it slides one place to the right?",
        "Do you have to look at the whole window to know its count, or only at the two ends?"],
 trigger="“How many of something in every window of length k” → slide a running count.",
 examples=[(["bandage",3],2,"The window age holds two vowels."),
           (["xyz",2],0,""),
           (["aeiou",2],2,"Every window of two is all vowels.")],
 tests=[["a",1],["b",1],["aaa",3],["abcde",5],["bcd",1],["ae",1]],
 gen=[{"seed":1201,"count":2,"args":[S(200000,"abcde"),I(90000,110000)]},
      {"seed":1202,"count":1,"args":[S(200000,LOWER),K(100000)]},
      {"seed":1203,"count":1,"args":[S(200000,"aeiou"),K(1)]}],
 cross=[{"seed":111,"count":150,"args":[S(10,"abcde"),I(1,10)]},
        {"seed":112,"count":150,"args":[S(6,"aeiobc"),I(1,6)]},
        {"seed":113,"count":100,"args":[S(2,"ab"),I(1,2)]}],
 ref="""
    public int maxVowels(String s, int k) {
        int inside = 0;
        for (int i = 0; i < k; i++) if (isVowel(s.charAt(i))) inside++;
        int best = inside;
        for (int r = k; r < s.length(); r++) {
            if (isVowel(s.charAt(r))) inside++;
            if (isVowel(s.charAt(r - k))) inside--;
            best = Math.max(best, inside);
        }
        return best;
    }

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }""",
 brute="""
    public int maxVowels(String s, int k) {
        int best = 0;
        for (int i = 0; i + k <= s.length(); i++) {
            int inside = 0;
            for (int j = i; j < i + k; j++) {
                char c = s.charAt(j);
                if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') inside++;
            }
            best = Math.max(best, inside);
        }
        return best;
    }""")

prob(slug="threshold-windows", stage=0, title="Windows Above a Threshold", difficulty="Easy",
 whats="Count the windows that qualify instead of finding the best one, comparing the sum with threshold times k so no division is needed.",
 f=fn("countWindowsAtLeast", "int", ("int[]", "nums"), ("int", "k"), ("int", "threshold")),
 statement="""
A factory logs hourly output and counts a shift of `k` hours as productive when its **average** output is at least `threshold`.

Return how many of the windows of `k` consecutive values in `nums` are productive.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^4", "0 <= threshold <= 10^4"],
 hints=["You are asked how many windows qualify, not which one is best. What changes in the loop?",
        "Comparing an average with a threshold invites rounding mistakes. Could you compare two whole numbers instead?"],
 trigger="“How many windows of length k pass an average test” → slide the sum and compare it with threshold times k.",
 examples=[([[2,2,2,2],2,2],3,"Every window of two averages exactly 2."),
           ([[1,1,5],2,3],1,"Only the window 1, 5 reaches an average of 3."),
           ([[1,2,3],3,10],0,"")],
 tests=[[[5],1,5],[[4],1,5],[[0,0],1,0],[[10000,10000],2,10000],[[1,2,3,4],2,2],[[0],1,0]],
 gen=[{"seed":1301,"count":2,"args":[arr(200000,0,10000),I(90000,110000),I(4000,6000)]},
      {"seed":1302,"count":1,"args":[arr(200000,0,10000),K(100000),K(5000)]},
      {"seed":1303,"count":1,"args":[arr(200000,0,2),K(1),K(1)]}],
 cross=[{"seed":121,"count":150,"args":[arr(8,0,9),I(1,8),I(0,9)]},
        {"seed":122,"count":150,"args":[arr(5,0,3),I(1,5),I(0,3)]},
        {"seed":123,"count":100,"args":[arr(1,0,2),K(1),I(0,2)]}],
 ref="""
    public int countWindowsAtLeast(int[] nums, int k, int threshold) {
        long need = (long) threshold * k;           // compare totals, never averages
        long sum = 0;
        for (int i = 0; i < k; i++) sum += nums[i];
        int good = sum >= need ? 1 : 0;
        for (int r = k; r < nums.length; r++) {
            sum += nums[r] - nums[r - k];
            if (sum >= need) good++;
        }
        return good;
    }""",
 brute="""
    public int countWindowsAtLeast(int[] nums, int k, int threshold) {
        int good = 0;
        for (int i = 0; i + k <= nums.length; i++) {
            long sum = 0;
            for (int j = i; j < i + k; j++) sum += nums[j];
            if (sum >= (long) threshold * k) good++;
        }
        return good;
    }""")

prob(slug="fewest-repaints", stage=0, title="Fewest Repaints", difficulty="Easy",
 whats="The cost of turning a stretch of k blocks all black is the number of white blocks inside it, so the answer is the cheapest window.",
 f=fn("minRepaints", "int", ("String", "blocks"), ("int", "k")),
 statement="""
A fence is made of blocks, each already painted black (`B`) or white (`W`). You want `k` black blocks in a row somewhere along the fence, and repainting one block costs one tin of paint.

Return the fewest tins needed.
""", constraints=["1 <= k <= blocks.length <= 2 * 10^5", "blocks consists of the characters 'B' and 'W'"],
 hints=["Repainting one white block costs one tin. What does the cost of a particular stretch of k blocks depend on?",
        "How does the number of white blocks change as that stretch slides one place along the fence?"],
 trigger="“Cheapest run of k identical items” → slide a window and count the odd ones out inside it.",
 examples=[(["WBBWWB",3],1,"The stretch BBW needs only its single white block repainted."),
           (["WWWW",2],2,""),
           (["BBB",3],0,"Three black blocks are already in a row.")],
 tests=[["B",1],["W",1],["WB",1],["WWB",2],["BWBWB",3],["WWWW",4]],
 gen=[{"seed":1401,"count":2,"args":[S(200000,"BW"),I(90000,110000)]},
      {"seed":1402,"count":1,"args":[S(200000,"BBBW"),K(100000)]},
      {"seed":1403,"count":1,"args":[S(200000,"W"),K(1)]}],
 cross=[{"seed":131,"count":150,"args":[S(8,"BW"),I(1,8)]},
        {"seed":132,"count":150,"args":[S(5,"BBW"),I(1,5)]},
        {"seed":133,"count":100,"args":[S(2,"BW"),I(1,2)]}],
 ref="""
    public int minRepaints(String blocks, int k) {
        int white = 0;
        for (int i = 0; i < k; i++) if (blocks.charAt(i) == 'W') white++;
        int best = white;
        for (int r = k; r < blocks.length(); r++) {
            if (blocks.charAt(r) == 'W') white++;
            if (blocks.charAt(r - k) == 'W') white--;
            best = Math.min(best, white);
        }
        return best;
    }""",
 brute="""
    public int minRepaints(String blocks, int k) {
        int best = Integer.MAX_VALUE;
        for (int i = 0; i + k <= blocks.length(); i++) {
            int white = 0;
            for (int j = i; j < i + k; j++) if (blocks.charAt(j) == 'W') white++;
            best = Math.min(best, white);
        }
        return best;
    }""")

prob(slug="take-from-ends", stage=0, title="Take k Cards From the Ends", difficulty="Medium",
 whats="Taking k cards from the two ends is the same as leaving a window of n minus k in the middle, so minimise that window instead.",
 f=fn("maxFromEnds", "long", ("int[]", "cards"), ("int", "k")),
 statement="""
A row of cards lies face up, each worth some points. On each of `k` turns you must take the card at the far left or the one at the far right of what is left.

Return the largest total you can finish with.
""", constraints=["1 <= k <= cards.length <= 2 * 10^5", "1 <= cards[i] <= 10^4"],
 hints=["The cards you take always come off the two ends. What shape does the part you leave behind have?",
        "That leftover part has a size you already know. What do you want to be true of it?",
        "If you know the total of the whole row, how do you get the total you took?"],
 trigger="“Take k items from the two ends” → minimise the fixed-size window of n − k you leave behind.",
 examples=[([[3,1,4,5,9],2],14,"Taking the last two cards gives 5 + 9 = 14."),
           ([[7],1],7,""),
           ([[1,2,3],3],6,"Every card is taken.")],
 tests=[[[5],1],[[1,1],1],[[1,100,1],1],[[1,100,1],2],[[10000,10000],2],[[2,3,4],2]],
 gen=[{"seed":1501,"count":2,"args":[arr(200000,1,10000),I(90000,110000)]},
      {"seed":1502,"count":1,"args":[arr(200000,1,10000),K(199999)]},
      {"seed":1503,"count":1,"args":[arr(200000,1,10000),K(200000)]}],
 cross=[{"seed":141,"count":150,"args":[arr(8,1,9),I(1,8)]},
        {"seed":142,"count":150,"args":[arr(5,1,4),I(1,5)]},
        {"seed":143,"count":100,"args":[arr(1,1,3),K(1)]}],
 ref="""
    public long maxFromEnds(int[] cards, int k) {
        int n = cards.length, middle = n - k;
        long total = 0;
        for (int x : cards) total += x;
        if (middle == 0) return total;
        long sum = 0;
        for (int i = 0; i < middle; i++) sum += cards[i];
        long leastLeftBehind = sum;
        for (int r = middle; r < n; r++) {
            sum += cards[r] - cards[r - middle];
            leastLeftBehind = Math.min(leastLeftBehind, sum);
        }
        return total - leastLeftBehind;
    }""",
 brute="""
    public long maxFromEnds(int[] cards, int k) {
        long best = Long.MIN_VALUE;
        for (int front = 0; front <= k; front++) {   // try every split between the two ends
            long sum = 0;
            for (int i = 0; i < front; i++) sum += cards[i];
            for (int i = 0; i < k - front; i++) sum += cards[cards.length - 1 - i];
            best = Math.max(best, sum);
        }
        return best;
    }""")

prob(slug="anagram-starts", stage=0, title="Where a Rearrangement Appears", difficulty="Medium",
 whats="The window has the pattern's length and you compare letter tallies, each slide changing only two of the 26 counts.",
 f=fn("anagramStarts", "List<Integer>", ("String", "text"), ("String", "pattern")),
 statement="""
A word puzzle hides a word inside a longer text, but its letters may have been shuffled. You want every place the shuffled word sits.

Return, in increasing order, every start index `i` such that the stretch of `text` beginning at `i` and as long as `pattern` uses exactly the same letters as `pattern`, counting repeats.
""", constraints=["1 <= text.length <= 2 * 10^5", "1 <= pattern.length <= 2 * 10^5",
                  "text and pattern consist of lowercase English letters"],
 hints=["Every stretch you care about has the same length. What is it?",
        "Two stretches are rearrangements of each other exactly when what agrees?",
        "When the window slides one place, how many of the 26 letter counts actually change?"],
 trigger="“Every place a rearrangement of a pattern appears” → a fixed-length window over letter tallies.",
 examples=[(["abxaba","ab"],[0,3,4],"The stretches at 0, 3 and 4 are ab, ab and ba."),
           (["aaa","aa"],[0,1],""),
           (["abc","dd"],[],"The pattern needs two d's and there are none.")],
 tests=[["a","a"],["a","b"],["ab","abc"],["aab","aba"],["abab","ba"],["zz","z"]],
 gen=[{"seed":1601,"count":1,"args":[S(200000,"abc"),S(100000,"abc")]},
      {"seed":1602,"count":1,"args":[S(200000,"abc"),S(50000,"abc")]},
      {"seed":1603,"count":1,"args":[S(200000,"ab"),S(3,"ab")]},
      {"seed":1604,"count":1,"args":[S(200000,LOWER),S(2,LOWER)]}],
 cross=[{"seed":151,"count":250,"args":[Sr(1,10,"ab"),Sr(1,4,"ab")]},
        {"seed":152,"count":150,"args":[Sr(1,8,"abc"),Sr(1,3,"abc")]}],
 ref="""
    public List<Integer> anagramStarts(String text, String pattern) {
        List<Integer> starts = new ArrayList<>();
        int n = text.length(), m = pattern.length();
        if (m > n) return starts;
        int[] need = new int[26], have = new int[26];
        for (int i = 0; i < m; i++) need[pattern.charAt(i) - 'a']++;
        int agree = 0;                              // letters whose two counts already match
        for (int c = 0; c < 26; c++) if (need[c] == 0) agree++;
        for (int r = 0; r < n; r++) {
            int in = text.charAt(r) - 'a';
            if (have[in] == need[in]) agree--;
            have[in]++;
            if (have[in] == need[in]) agree++;
            if (r >= m) {
                int out = text.charAt(r - m) - 'a';
                if (have[out] == need[out]) agree--;
                have[out]--;
                if (have[out] == need[out]) agree++;
            }
            if (r >= m - 1 && agree == 26) starts.add(r - m + 1);
        }
        return starts;
    }""",
 brute="""
    public List<Integer> anagramStarts(String text, String pattern) {
        List<Integer> starts = new ArrayList<>();
        int n = text.length(), m = pattern.length();
        int[] need = new int[26];
        for (int i = 0; i < m; i++) need[pattern.charAt(i) - 'a']++;
        for (int i = 0; i + m <= n; i++) {
            int[] have = new int[26];
            for (int j = i; j < i + m; j++) have[text.charAt(j) - 'a']++;
            boolean same = true;
            for (int c = 0; c < 26; c++) if (have[c] != need[c]) { same = false; break; }
            if (same) starts.add(i);
        }
        return starts;
    }""")


# ============================== Stage 2: longest valid window ==============================
prob(slug="longest-unique-run", stage=1, title="Longest Run Without a Repeat", difficulty="Medium",
 whats="The window changes size: extend it to the right, and when a character repeats, move the left edge past the earlier copy.",
 f=fn("longestUnique", "int", ("String", "s")),
 statement="""
A password checker rewards long stretches of a passphrase in which no letter is used twice.

Return the length of the longest stretch of consecutive characters of `s` in which every character is different.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists of lowercase English letters"],
 hints=["Grow the window to the right one character at a time. What makes it stop being valid?",
        "When a character repeats, where is the nearest place the left edge could move to so the window is valid again?",
        "Is it ever useful to move the left edge back towards the start of the string?"],
 trigger="“Longest stretch with no repeats” → a window whose left edge jumps past the previous copy of the entering character.",
 examples=[(["effort"],4,"The stretch fort uses four different letters."),
           (["aaaa"],1,""),
           (["abcd"],4,"The whole string already has no repeats.")],
 tests=[["a"],["aa"],["ab"],["abba"],["abcabcd"],["zxyz"]],
 gen=[{"seed":1701,"count":2,"args":[S(200000,"abc")]},
      {"seed":1702,"count":1,"args":[S(200000,LOWER)]},
      {"seed":1703,"count":1,"args":[S(200000,"ab")]}],
 cross=[{"seed":161,"count":250,"args":[Sr(1,10,"abc")]},
        {"seed":162,"count":150,"args":[Sr(1,8,"abcdef")]}],
 ref="""
    public int longestUnique(String s) {
        int[] lastAt = new int[26];
        Arrays.fill(lastAt, -1);
        int left = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            int c = s.charAt(r) - 'a';
            if (lastAt[c] >= left) left = lastAt[c] + 1;   // jump past the earlier copy
            lastAt[c] = r;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestUnique(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++)
            for (int j = i; j < s.length(); j++) {
                boolean[] seen = new boolean[26];       // check this stretch from scratch
                boolean unique = true;
                for (int t = i; t <= j; t++) {
                    int c = s.charAt(t) - 'a';
                    if (seen[c]) { unique = false; break; }
                    seen[c] = true;
                }
                if (unique) best = Math.max(best, j - i + 1);
            }
        return best;
    }""")

prob(slug="longest-ones-k-flips", stage=1, title="Longest Run of Ones After k Flips", difficulty="Medium",
 whats="“Flip at most k zeros” is just a rule about the window: it is valid while it holds at most k zeros.",
 f=fn("longestOnes", "int", ("int[]", "bits"), ("int", "k")),
 statement="""
A production line records each item as good (`1`) or faulty (`0`). You may repair at most `k` faulty items, and you want the longest unbroken run of good items you can end up with.

Return the length of the longest stretch of `bits` containing at most `k` zeros.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits[i] is 0 or 1", "0 <= k <= bits.length"],
 hints=["Repairs are free up to k of them. Restate the question as a property of the stretch itself.",
        "Once a window holds too many zeros, what has to happen before it can grow again?",
        "Each time you extend to the right by one, how far does the left edge ever need to move?"],
 trigger="“Longest run after at most k changes” → a window valid while it contains at most k bad items.",
 examples=[([[1,0,0,1,1,0,1],1],4,"Repairing the zero at index 5 joins the ones at 3, 4 and 6 into a run of four."),
           ([[0,0],0],0,"No repairs are allowed and there are no good items."),
           ([[1,1],0],2,"")],
 tests=[[[1],0],[[0],0],[[0],1],[[0,0,0],2],[[1,0,1],1],[[1,1,1],0]],
 gen=[{"seed":1801,"count":2,"args":[bits(200000),I(90000,110000)]},
      {"seed":1802,"count":1,"args":[bits(200000),K(0)]},
      {"seed":1803,"count":1,"args":[choice(200000,[1,1,1,0]),I(50000,60000)]}],
 cross=[{"seed":171,"count":250,"args":[bitsr(1,12),I(0,6)]},
        {"seed":172,"count":150,"args":[choice_r(1,10,[0,1]),I(0,4)]}],
 ref="""
    public int longestOnes(int[] bits, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int r = 0; r < bits.length; r++) {
            if (bits[r] == 0) zeros++;
            while (zeros > k) if (bits[left++] == 0) zeros--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestOnes(int[] bits, int k) {
        int best = 0;
        for (int i = 0; i < bits.length; i++) {
            int zeros = 0;
            for (int j = i; j < bits.length; j++) {
                if (bits[j] == 0) zeros++;
                if (zeros > k) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

prob(slug="longest-two-types", stage=1, title="Longest Stretch of Two Kinds", difficulty="Medium",
 whats="The rule is now about distinct values, so the window needs a tally and shrinks as soon as a third kind appears.",
 f=fn("longestTwoTypes", "int", ("int[]", "items")),
 statement="""
A picker walks along a shelf with two baskets, and each basket can only hold one kind of item. They must pick from consecutive positions and may not skip any.

Return the largest number of items that can be collected, that is the length of the longest stretch of `items` using at most two distinct values.
""", constraints=["1 <= items.length <= 2 * 10^5", "1 <= items[i] <= 10^9"],
 hints=["What exactly makes a stretch invalid here?",
        "To know how many kinds are inside the window, what do you have to keep as it moves?",
        "When the left edge moves past a value, how do you tell whether that kind has left the window completely?"],
 trigger="“Longest stretch with at most two kinds” → a window with a count map, shrinking when a third kind enters.",
 examples=[([[3,3,7,7,3,9]],5,"The stretch 3, 3, 7, 7, 3 uses only two kinds."),
           ([[1,2,3]],2,""),
           ([[5,5,5]],3,"One kind is within the limit of two.")],
 tests=[[[1]],[[1,2]],[[1,2,3,4]],[[1,1,2,2,1,1]],[[1,2,1,3,1]],[[7,7]]],
 gen=[{"seed":1901,"count":2,"args":[choice(200000,[1,2])]},
      {"seed":1902,"count":1,"args":[arr(200000,1,3)]},
      {"seed":1903,"count":1,"args":[arr(200000,1,1000000000)]}],
 cross=[{"seed":181,"count":250,"args":[arrr(1,10,1,4)]},
        {"seed":182,"count":150,"args":[choice_r(1,10,[1,2,3])]}],
 ref="""
    public int longestTwoTypes(int[] items) {
        Map<Integer, Integer> inside = new HashMap<>();
        int left = 0, best = 0;
        for (int r = 0; r < items.length; r++) {
            inside.merge(items[r], 1, Integer::sum);
            while (inside.size() > 2) {
                int out = items[left++];
                if (inside.merge(out, -1, Integer::sum) == 0) inside.remove(out);
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestTwoTypes(int[] items) {
        int best = 0;
        for (int i = 0; i < items.length; i++) {
            Set<Integer> kinds = new HashSet<>();
            for (int j = i; j < items.length; j++) {
                kinds.add(items[j]);
                if (kinds.size() > 2) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

prob(slug="best-unique-sum", stage=1, title="Best Total Without a Repeat", difficulty="Medium",
 whats="The same no-repeats window as before, but you carry a running total and maximise it instead of the length.",
 f=fn("maxUniqueSum", "long", ("int[]", "nums")),
 statement="""
A collector may buy a run of consecutive lots at an auction, but the catalogue forbids buying two lots with the same reference number.

Return the largest total value of a stretch of consecutive entries of `nums` in which no value is repeated.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9"],
 hints=["The rule for a valid stretch is the one from the earlier no-repeats rung. What is different about what you are measuring?",
        "While the left edge moves rightwards, how do you keep the window's total correct?",
        "Does the best total always come from the longest valid window?"],
 trigger="“Best total over stretches with no repeated value” → the no-repeats window carrying a running sum.",
 examples=[([[4,2,4,5,6]],17,"The stretch 2, 4, 5, 6 has no repeats and totals 17."),
           ([[7,7,7]],7,""),
           ([[1,2,3]],6,"The whole array has no repeats.")],
 tests=[[[5]],[[1,1]],[[1000000000,1000000000]],[[2,1,2,1]],[[1,2,3,1]],[[3,3,3,4]]],
 gen=[{"seed":2001,"count":2,"args":[arr(200000,1,1000000000)]},
      {"seed":2002,"count":1,"args":[arr(200000,1,1000)]},
      {"seed":2003,"count":1,"args":[choice(200000,[1,2,3])]}],
 cross=[{"seed":191,"count":250,"args":[arrr(1,10,1,6)]},
        {"seed":192,"count":150,"args":[arrr(1,9,1,1000000000)]}],
 ref="""
    public long maxUniqueSum(int[] nums) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        long sum = 0, best = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            Integer prev = lastAt.get(nums[r]);
            if (prev != null)
                while (left <= prev) sum -= nums[left++];   // drop everything up to the old copy
            sum += nums[r];
            lastAt.put(nums[r], r);
            best = Math.max(best, sum);
        }
        return best;
    }""",
 brute="""
    public long maxUniqueSum(int[] nums) {
        long best = 0;
        for (int i = 0; i < nums.length; i++) {
            Set<Integer> seen = new HashSet<>();
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                if (!seen.add(nums[j])) break;
                sum += nums[j];
                best = Math.max(best, sum);
            }
        }
        return best;
    }""")

prob(slug="budget-substring", stage=1, title="Longest Stretch Within Budget", difficulty="Medium",
 whats="The window's rule is a running cost: it stays valid while the total distance between the two strings inside it fits the budget.",
 f=fn("longestWithinBudget", "int", ("String", "s"), ("String", "t"), ("int", "budget")),
 statement="""
A printer can nudge a letter along the alphabet, and moving one letter by one place costs one unit. You want to make some stretch of `s` read exactly like the matching stretch of `t`, spending no more than `budget`.

The two strings have the same length. Changing `s[i]` into `t[i]` costs the gap between the two letters in the alphabet. Return the length of the longest stretch you can afford to convert.
""", constraints=["1 <= s.length <= 2 * 10^5", "t.length == s.length", "0 <= budget <= 10^6",
                  "s and t consist of lowercase English letters"],
 hints=["What does a single position inside the window cost, and what does the whole window cost?",
        "When does a window stop being affordable, and what is the only way to make it affordable again?",
        "Does the left edge ever have to move back towards the start?"],
 trigger="“Longest stretch you can afford to change” → a window carrying a running cost, shrinking while over budget.",
 examples=[(["abcd","bcdf",3],3,"Turning abc into bcd costs 1 + 1 + 1, exactly the budget."),
           (["aa","aa",0],2,"They already agree, so the cost is zero."),
           (["ab","zz",1],0,"Even one letter costs far more than the budget.")],
 tests=[["a","a",0],["a","b",0],["a","b",1],["abc","abc",0],["az","za",50],["aaa","bbb",2]],
 gen=[{"seed":2101,"count":2,"args":[S(200000,"abc"),S(200000,"abc"),I(500000,1000000)]},
      {"seed":2102,"count":1,"args":[S(200000,LOWER),S(200000,LOWER),K(1000000)]},
      {"seed":2103,"count":1,"args":[S(200000,"ab"),S(200000,"ab"),K(0)]}],
 cross=[{"seed":201,"count":150,"args":[S(6,"abc"),S(6,"abc"),I(0,10)]},
        {"seed":202,"count":150,"args":[S(10,"abcd"),S(10,"abcd"),I(0,20)]},
        {"seed":203,"count":100,"args":[S(1,"ab"),S(1,"ab"),I(0,2)]}],
 ref="""
    public int longestWithinBudget(String s, String t, int budget) {
        int left = 0, best = 0;
        long cost = 0;
        for (int r = 0; r < s.length(); r++) {
            cost += Math.abs(s.charAt(r) - t.charAt(r));
            while (cost > budget) cost -= Math.abs(s.charAt(left) - t.charAt(left++));
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestWithinBudget(String s, String t, int budget) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            long cost = 0;
            for (int j = i; j < s.length(); j++) {
                cost += Math.abs(s.charAt(j) - t.charAt(j));
                if (cost > budget) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

prob(slug="longest-repeat-after-changes", stage=1, title="Longest Run After k Replacements", difficulty="Medium",
 whats="The window is valid while its length minus the count of its most frequent letter is at most k.",
 f=fn("longestRepeatAfterChanges", "int", ("String", "s"), ("int", "k")),
 statement="""
A banner is printed as a row of letters and you may re-print at most `k` of them, each becoming any letter you like. You want the longest unbroken run of one single letter.

Return the length of the longest stretch of `s` that can be made all the same letter using at most `k` replacements.
""", constraints=["1 <= s.length <= 2 * 10^5", "0 <= k <= s.length", "s consists of lowercase English letters"],
 hints=["You may replace up to k letters inside a stretch. Which letter would you keep, and which ones would you replace?",
        "So what is the test for a stretch being achievable, written in terms of its length and its most frequent letter?",
        "Suppose you never let your record of the most frequent count go down as the window moves. Could the answer then come out too large?"],
 trigger="“Longest run after k replacements” → a window valid while length minus its most frequent count is at most k.",
 examples=[(["aabab",1],4,"Replacing the b in aaba gives four a's in a row."),
           (["abcd",0],1,"With no replacements the best run is a single letter."),
           (["aaaa",2],4,"")],
 tests=[["a",0],["ab",0],["ab",1],["aabb",1],["abab",2],["aaa",0]],
 gen=[{"seed":2201,"count":2,"args":[S(200000,"ab"),I(90000,110000)]},
      {"seed":2202,"count":1,"args":[S(200000,"abcdefghij"),K(100000)]},
      {"seed":2203,"count":1,"args":[S(200000,"abc"),K(0)]}],
 cross=[{"seed":211,"count":150,"args":[S(10,"ab"),I(0,10)]},
        {"seed":212,"count":150,"args":[S(8,"abc"),I(0,8)]},
        {"seed":213,"count":100,"args":[S(3,"ab"),I(0,3)]}],
 ref="""
    public int longestRepeatAfterChanges(String s, int k) {
        int[] count = new int[26];
        int left = 0, mostSeen = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            // mostSeen is never lowered: a window can only beat the record once the record itself grows
            mostSeen = Math.max(mostSeen, ++count[s.charAt(r) - 'a']);
            while (r - left + 1 - mostSeen > k) count[s.charAt(left++) - 'a']--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestRepeatAfterChanges(String s, int k) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            int mostSeen = 0;
            for (int j = i; j < s.length(); j++) {
                mostSeen = Math.max(mostSeen, ++count[s.charAt(j) - 'a']);
                if (j - i + 1 - mostSeen <= k) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

# ============================== Stage 3: shortest valid window ==============================
prob(slug="shortest-sum-at-least", stage=2, title="Shortest Stretch Reaching a Total", difficulty="Medium",
 whats="The loop flips round: the moment the window is valid you record its length and shrink from the left while it stays valid.",
 f=fn("shortestAtLeast", "int", ("int[]", "nums"), ("int", "target")),
 statement="""
A courier loading a van wants to reach a delivery weight of at least `target` using as few consecutive parcels from the belt as possible.

Return the length of the shortest stretch of `nums` whose total is at least `target`, or `0` if no stretch reaches it. Every value is positive.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^4", "1 <= target <= 10^9"],
 hints=["Here you want the shortest valid window rather than the longest. Where in the loop does that change what you record?",
        "Once the window is valid, is there any point checking the shorter windows inside it?",
        "Why does shrinking from the left eventually make the window invalid again?"],
 trigger="“Shortest stretch reaching a total” → grow until valid, then shrink while it stays valid, recording the length.",
 examples=[([[1,4,2,8],9],2,"The pair 2, 8 already totals 10."),
           ([[1,1,1],10],0,"Even all of them together fall short."),
           ([[5,5],5],1,"")],
 tests=[[[1],1],[[1],2],[[10000,10000],20000],[[1,2,3,4],10],[[9,1,1],9],[[1,1,1,1],2]],
 gen=[{"seed":2301,"count":2,"args":[arr(200000,1,100),K(1000000000)]},
      {"seed":2302,"count":1,"args":[arr(200000,1,10000),I(500000000,1000000000)]},
      {"seed":2303,"count":1,"args":[arr(200000,1,10000),K(1)]}],
 cross=[{"seed":221,"count":250,"args":[arrr(1,10,1,9),I(1,30)]},
        {"seed":222,"count":150,"args":[arrr(1,8,1,3),I(1,12)]}],
 ref="""
    public int shortestAtLeast(int[] nums, int target) {
        int left = 0, best = Integer.MAX_VALUE;
        long sum = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum >= target) {                 // shrink while it still reaches the target
                best = Math.min(best, r - left + 1);
                sum -= nums[left++];
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }""",
 brute="""
    public int shortestAtLeast(int[] nums, int target) {
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum >= target) { best = Math.min(best, j - i + 1); break; }
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }""")

prob(slug="zero-from-ends", stage=2, title="Clear a Total From the Ends", difficulty="Medium",
 whats="Removing a prefix and a suffix adding to x is the same as keeping the longest middle window whose total is everything minus x.",
 f=fn("minOpsFromEnds", "int", ("int[]", "nums"), ("int", "x")),
 statement="""
A warehouse clears stock from the two ends of a shelf. Each move takes the leftmost or the rightmost crate, and you must clear crates adding up to exactly `x`.

Return the fewest moves needed, or `-1` if no combination of moves removes exactly `x`. Every value is positive.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^4", "1 <= x <= 10^9"],
 hints=["You remove some crates from the front and some from the back. What is left in the middle, and what must its total be?",
        "You now want that middle part to be as long as possible. Which earlier rung is that?",
        "What should you return when no middle part has the right total?"],
 trigger="“Remove from both ends to hit an exact total” → keep the longest middle window whose total is the complement.",
 examples=[([[2,1,4,3],6],3,"Taking 2 and 1 from the front and 3 from the back removes exactly 6."),
           ([[1,1],5],-1,"There is not even that much on the shelf."),
           ([[5],5],1,"")],
 tests=[[[1],1],[[1],2],[[1,2],3],[[3,2,20,1,1,3],10],[[1,1,1,1],4],[[10000,10000],10000]],
 gen=[{"seed":2401,"count":2,"args":[arr(200000,1,100),K(1000000000)]},
      {"seed":2402,"count":1,"args":[arr(200000,1,10000),I(500000000,1000000000)]},
      {"seed":2403,"count":1,"args":[arr(200000,1,10000),I(1,1000)]}],
 cross=[{"seed":231,"count":250,"args":[arrr(1,10,1,9),I(1,40)]},
        {"seed":232,"count":150,"args":[arrr(1,8,1,3),I(1,16)]}],
 ref="""
    public int minOpsFromEnds(int[] nums, int x) {
        long total = 0;
        for (int v : nums) total += v;
        long want = total - x;
        if (want < 0) return -1;
        int left = 0, longest = -1;
        long sum = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > want && left <= r) sum -= nums[left++];
            if (sum == want) longest = Math.max(longest, r - left + 1);
        }
        return longest < 0 ? -1 : nums.length - longest;
    }""",
 brute="""
    public int minOpsFromEnds(int[] nums, int x) {
        int n = nums.length, best = -1;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        for (int front = 0; front <= n; front++)
            for (int back = 0; front + back <= n; back++) {
                long removed = prefix[front] + (prefix[n] - prefix[n - back]);
                if (removed == x && (best < 0 || front + back < best)) best = front + back;
            }
        return best;
    }""")

prob(slug="smallest-covering-window", stage=2, title="Smallest Covering Window", difficulty="Hard",
 whats="Carry a count of how many required letters are still missing, and shrink the window while nothing is missing.",
 f=fn("minCoverWindow", "String", ("String", "s"), ("String", "t")),
 statement="""
A shopper walks past a row of market stalls, each selling one kind of fruit, and needs a shopping list filled. They want to visit the shortest unbroken run of stalls that supplies every item on the list, counting repeats.

Return the shortest stretch of `s` that contains every character of `t`, including repeats. If several stretches are equally short, return the **leftmost** one. Return the empty string if no stretch works.
""", constraints=["1 <= s.length <= 2 * 10^5", "1 <= t.length <= 2 * 10^5",
                  "s and t consist of lowercase English letters"],
 hints=["A window is good once it holds enough of every required letter. How can you check that without re-reading all 26 counts each time?",
        "Once a window is good, why is it worth shrinking it from the left before moving on?",
        "Among several equally short answers, which one does your loop reach first?"],
 trigger="“Shortest stretch containing everything required” → a window plus a count of still-missing items.",
 examples=[(["azbzcab","abc"],"cab","The last three characters already supply a, b and c."),
           (["aa","aaa"],"","There are not enough a's anywhere."),
           (["xaybz","ab"],"ayb","")],
 tests=[["a","a"],["a","b"],["ab","ab"],["aab","ab"],["abab","ab"],["abba","ab"]],
 gen=[{"seed":2501,"count":1,"args":[S(200000,"abc"),S(50000,"abc")]},
      {"seed":2502,"count":1,"args":[S(200000,"abcde"),S(100000,"abcde")]},
      {"seed":2503,"count":1,"args":[S(200000,"ab"),S(120000,"ab")]},
      {"seed":2504,"count":1,"args":[S(200000,"abc"),S(3,"abc")]}],
 cross=[{"seed":241,"count":250,"args":[Sr(1,12,"abc"),Sr(1,4,"abc")]},
        {"seed":242,"count":150,"args":[Sr(1,8,"ab"),Sr(1,3,"ab")]}],
 ref="""
    public String minCoverWindow(String s, String t) {
        int[] need = new int[26];
        int missing = t.length();
        for (int i = 0; i < t.length(); i++) need[t.charAt(i) - 'a']++;
        int bestLeft = 0, bestLen = Integer.MAX_VALUE, left = 0;
        for (int r = 0; r < s.length(); r++) {
            if (need[s.charAt(r) - 'a']-- > 0) missing--;
            while (missing == 0) {
                if (r - left + 1 < bestLen) {       // strict, so the leftmost shortest wins
                    bestLen = r - left + 1;
                    bestLeft = left;
                }
                if (need[s.charAt(left++) - 'a']++ >= 0) missing++;
            }
        }
        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestLeft, bestLeft + bestLen);
    }""",
 brute="""
    public String minCoverWindow(String s, String t) {
        int[] need = new int[26];
        for (int i = 0; i < t.length(); i++) need[t.charAt(i) - 'a']++;
        int bestLeft = -1, bestLen = Integer.MAX_VALUE;
        for (int i = 0; i < s.length(); i++) {
            int[] have = new int[26];
            for (int j = i; j < s.length(); j++) {
                have[s.charAt(j) - 'a']++;
                boolean covers = true;
                for (int c = 0; c < 26; c++) if (have[c] < need[c]) { covers = false; break; }
                if (covers) {
                    if (j - i + 1 < bestLen) { bestLen = j - i + 1; bestLeft = i; }
                    break;                          // shortest stretch starting at i
                }
            }
        }
        return bestLeft < 0 ? "" : s.substring(bestLeft, bestLeft + bestLen);
    }""")


# ============================== Stage 4: counting windows ==============================
prob(slug="product-below-k", stage=3, title="Stretches With a Small Product", difficulty="Medium",
 whats="Counting rather than maximising: each valid window from l to r contributes r minus l plus one new stretches, the ones ending at r.",
 f=fn("countProductBelow", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A quality report multiplies the scores of consecutive batches and flags a run as safe when the product stays below `k`.

Count the stretches of consecutive values of `nums` whose product is strictly less than `k`. Every value is at least `1`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^6", "1 <= k <= 10^6"],
 hints=["Suppose the window from l to r is valid. How many of the stretches that end at r are valid?",
        "If a window is valid, is every window inside it valid too?",
        "What should happen when a single value is already too big on its own?"],
 trigger="“How many stretches have a product under k” → a window where each valid position adds r − l + 1.",
 examples=[([[10,3,2,6],20],6,"The four single values, plus 3, 2 and 2, 6."),
           ([[1,1,1],2],6,"All six stretches have product 1."),
           ([[5,5],3],0,"Even a single 5 is too big.")],
 tests=[[[1],2],[[2],2],[[1,1],2],[[1000000],1000000],[[1,1000000],1000000],[[2,3],7]],
 gen=[{"seed":2601,"count":2,"args":[arr(200000,1,1),K(2)]},
      {"seed":2602,"count":1,"args":[arr(200000,1,1000000),I(500000,1000000)]},
      {"seed":2603,"count":1,"args":[arr(200000,1,2),K(1000000)]}],
 cross=[{"seed":251,"count":250,"args":[arrr(1,10,1,6),I(1,30)]},
        {"seed":252,"count":150,"args":[arrr(1,8,1,3),I(1,10)]}],
 ref="""
    public long countProductBelow(int[] nums, int k) {
        long count = 0, product = 1;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            product *= nums[r];
            while (left <= r && product >= k) product /= nums[left++];
            count += r - left + 1;                  // every stretch ending at r that starts at or after left
        }
        return count;
    }""",
 brute="""
    public long countProductBelow(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            long product = 1;
            for (int j = i; j < nums.length; j++) {
                product *= nums[j];
                if (product >= k) break;
                count++;
            }
        }
        return count;
    }""")

prob(slug="score-below-k", stage=3, title="Stretches With a Small Score", difficulty="Hard",
 whats="The same counting step with a score that multiplies the window's total by its length, so the arithmetic has to be done in long.",
 f=fn("countScoreBelow", "long", ("int[]", "nums"), ("long", "k")),
 statement="""
A reviewer scores a run of consecutive articles by multiplying the total number of words by how many articles there are, and counts the run as short enough when that score stays below `k`.

Count the stretches of consecutive values of `nums` whose total multiplied by their length is strictly less than `k`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^5", "1 <= k <= 10^15"],
 hints=["The score mixes the total and the length. If you shrink the window from the left, what happens to each of them?",
        "So does the counting step from the previous rung still apply here?",
        "How large can a score get, and does it still fit in 32 bits?"],
 trigger="“Count stretches under a combined size-and-total measure” → the same window count, done in long arithmetic.",
 examples=[([[1,1,1],4],3,"Each single 1 scores 1, but a pair already scores 2 × 2 = 4."),
           ([[2,1,4],10],4,"The three singles plus the pair 2, 1, which scores 3 × 2 = 6."),
           ([[5],5],0,"A single 5 scores exactly 5, which is not below 5.")],
 tests=[[[1],2],[[1],1],[[1,1],1],[[100000],1000000000000000],[[1,2,3],1000000000000000],[[3,3],100]],
 gen=[{"seed":2701,"count":2,"args":[arr(200000,1,1),K(1000000000000000)]},
      {"seed":2702,"count":1,"args":[arr(200000,1,100000),I(1000000,100000000)]},
      {"seed":2703,"count":1,"args":[arr(200000,1,10),K(1000)]}],
 cross=[{"seed":261,"count":250,"args":[arrr(1,10,1,9),I(1,200)]},
        {"seed":262,"count":150,"args":[arrr(1,8,1,3),I(1,40)]}],
 ref="""
    public long countScoreBelow(int[] nums, long k) {
        long count = 0, sum = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (left <= r && sum * (r - left + 1) >= k) sum -= nums[left++];
            count += r - left + 1;
        }
        return count;
    }""",
 brute="""
    public long countScoreBelow(int[] nums, long k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum * (j - i + 1) >= k) break;
                count++;
            }
        }
        return count;
    }""")

prob(slug="all-three-letters", stage=3, title="Stretches Holding All Three", difficulty="Medium",
 whats="Once a window holds all three letters, every extension of it to the right does too, so they can be counted in one step.",
 f=fn("countWithAllThree", "long", ("String", "s")),
 statement="""
A traffic light logs its colour each second as `a`, `b` or `c`. An inspector wants to know how many stretches of the log show all three colours at least once.

Count the stretches of consecutive characters of `s` that contain at least one `a`, one `b` and one `c`.
""", constraints=["1 <= s.length <= 2 * 10^5", "s consists only of the characters 'a', 'b' and 'c'"],
 hints=["Fix the right end of the stretch. How far to the right can its start be and still catch all three letters?",
        "If a stretch starting at l works, what about one starting before l?",
        "What do you need to remember about each of the three letters as you sweep?"],
 trigger="“Count stretches containing all of something” → for each right end, every start up to the last-seen limit works.",
 examples=[(["abcabc"],10,"Ten of the stretches show all three colours."),
           (["aaa"],0,"Only one colour ever appears."),
           (["abc"],1,"")],
 tests=[["a"],["abc"],["cba"],["aabbcc"],["abcc"],["cab"]],
 gen=[{"seed":2801,"count":2,"args":[S(200000,"abc")]},
      {"seed":2802,"count":1,"args":[S(200000,"aabbcc")]},
      {"seed":2803,"count":1,"args":[S(200000,"ab")]}],
 cross=[{"seed":271,"count":250,"args":[Sr(1,12,"abc")]},
        {"seed":272,"count":150,"args":[Sr(1,8,"abc")]}],
 ref="""
    public long countWithAllThree(String s) {
        int[] lastAt = {-1, -1, -1};
        long count = 0;
        for (int r = 0; r < s.length(); r++) {
            lastAt[s.charAt(r) - 'a'] = r;
            // the start may be anywhere up to the earliest of the three latest sightings
            count += Math.min(lastAt[0], Math.min(lastAt[1], lastAt[2])) + 1;
        }
        return count;
    }""",
 brute="""
    public long countWithAllThree(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {
            boolean[] seen = new boolean[3];
            for (int j = i; j < s.length(); j++) {
                seen[s.charAt(j) - 'a'] = true;
                if (seen[0] && seen[1] && seen[2]) count++;
            }
        }
        return count;
    }""")

prob(slug="max-at-least-k-times", stage=3, title="Stretches Repeating the Largest Value", difficulty="Medium",
 whats="Only copies of one particular value matter, so the window counts those and every start before its left edge works.",
 f=fn("countMaxAtLeastK", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A climbing gym logs the grade of each route on a wall. A section of consecutive routes counts as tough when it includes the wall's hardest grade at least `k` times.

Let `M` be the largest value anywhere in `nums`. Count the stretches of consecutive values that contain at least `k` copies of `M`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^6", "1 <= k <= nums.length"],
 hints=["Which value are you counting copies of, and how do you find it before you start sweeping?",
        "For a fixed right end, how far right can the window's start move before there are too few copies?",
        "Every start before that point gives a valid stretch. How many starts is that?"],
 trigger="“Count stretches where one value appears at least k times” → a window tracking copies of just that value.",
 examples=[([[1,3,2,3,3],2],6,"Six stretches contain at least two 3s."),
           ([[5,5],1],3,"Every stretch contains a 5."),
           ([[1,2,3],2],0,"There is only one 3.")],
 tests=[[[1],1],[[1,1],2],[[2,1,2],2],[[7,7,7],2],[[1,2],1],[[3,3,3],3]],
 gen=[{"seed":2901,"count":2,"args":[arr(200000,1,1),K(1)]},
      {"seed":2902,"count":1,"args":[arr(200000,1,1000000),I(1,3)]},
      {"seed":2903,"count":1,"args":[choice(200000,[1,1,1,5]),I(1,5)]}],
 cross=[{"seed":281,"count":150,"args":[arr(8,1,3),I(1,8)]},
        {"seed":282,"count":150,"args":[arr(10,1,2),I(1,5)]},
        {"seed":283,"count":100,"args":[arr(3,1,4),I(1,3)]}],
 ref="""
    public long countMaxAtLeastK(int[] nums, int k) {
        int biggest = nums[0];
        for (int x : nums) biggest = Math.max(biggest, x);
        long count = 0;
        int left = 0, copies = 0;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == biggest) copies++;
            while (copies >= k) {                   // push left as far as it will go
                if (nums[left] == biggest) copies--;
                left++;
            }
            count += left;                          // every start before left still has enough copies
        }
        return count;
    }""",
 brute="""
    public long countMaxAtLeastK(int[] nums, int k) {
        int biggest = nums[0];
        for (int x : nums) biggest = Math.max(biggest, x);
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            int copies = 0;
            for (int j = i; j < nums.length; j++) {
                if (nums[j] == biggest) copies++;
                if (copies >= k) count++;
            }
        }
        return count;
    }""")

# ============================== Stage 5: exactly K = atMost(K) - atMost(K-1) ==============================
prob(slug="binary-sum-goal", stage=4, title="Stretches Totalling Exactly the Goal", difficulty="Medium",
 whats="“Exactly the goal” will not shrink cleanly but “at most the goal” will, and exactly g is atMost(g) minus atMost(g − 1).",
 f=fn("countSumExactly", "long", ("int[]", "bits"), ("int", "goal")),
 statement="""
A turnstile logs each minute as busy (`1`) or quiet (`0`). An analyst wants the number of time ranges in which exactly `goal` people came through.

Count the stretches of consecutive values of `bits` whose total is exactly `goal`.
""", constraints=["1 <= bits.length <= 2 * 10^5", "bits[i] is 0 or 1", "0 <= goal <= bits.length"],
 hints=["Try shrinking a window to make its total exactly the goal. Why does that not work cleanly?",
        "Which version of the question does shrink nicely: exactly the goal, or no more than the goal?",
        "If you can count the windows with a total of at most g, how do you get exactly g from that?"],
 trigger="“Count stretches with an exact total” → atMost(goal) − atMost(goal − 1).",
 examples=[([[1,0,1,0,1],2],4,"Four stretches add up to exactly 2."),
           ([[0,0,0],0],6,"Every one of the six stretches totals 0."),
           ([[1,1],1],2,"")],
 tests=[[[1],1],[[1],0],[[0],0],[[0,0],0],[[1,1,1],2],[[1,0,0,1],1]],
 gen=[{"seed":3001,"count":2,"args":[bits(200000),I(90000,110000)]},
      {"seed":3002,"count":1,"args":[arr(200000,0,0),K(0)]},
      {"seed":3003,"count":1,"args":[choice(200000,[0,0,0,1]),I(1,100)]}],
 cross=[{"seed":291,"count":250,"args":[bitsr(1,12),I(0,6)]},
        {"seed":292,"count":150,"args":[choice_r(1,10,[0,1]),I(0,4)]}],
 ref="""
    public long countSumExactly(int[] bits, int goal) {
        return atMost(bits, goal) - atMost(bits, goal - 1);
    }

    /** Stretches whose total is at most goal; this one does shrink cleanly. */
    private long atMost(int[] bits, int goal) {
        if (goal < 0) return 0;
        long count = 0;
        int left = 0, sum = 0;
        for (int r = 0; r < bits.length; r++) {
            sum += bits[r];
            while (sum > goal) sum -= bits[left++];
            count += r - left + 1;
        }
        return count;
    }""",
 brute="""
    public long countSumExactly(int[] bits, int goal) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {
            int sum = 0;
            for (int j = i; j < bits.length; j++) {
                sum += bits[j];
                if (sum == goal) count++;
            }
        }
        return count;
    }""")

prob(slug="k-odd-subarrays", stage=4, title="Stretches With Exactly k Odd Numbers", difficulty="Medium",
 whats="Transform first: replace every odd number by 1 and every even one by 0, and it is the previous rung.",
 f=fn("countWithKOdd", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A lottery draws a number each round and a run of consecutive rounds is called lucky when exactly `k` of its numbers are odd.

Count the stretches of consecutive values of `nums` containing exactly `k` odd numbers.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^9", "0 <= k <= nums.length"],
 hints=["Only one thing about each number matters here. What is it?",
        "Once every number has been replaced by that one fact, which rung have you landed on?"],
 trigger="“Count stretches with exactly k odd numbers” → map odd to 1, then count exact totals.",
 examples=[([[1,2,3,4],2],2,"The stretches 1,2,3 and 1,2,3,4 each hold two odd numbers."),
           ([[2,4,6],0],6,"There are no odd numbers at all, so every stretch qualifies."),
           ([[1,1],1],2,"")],
 tests=[[[1],1],[[2],0],[[1],0],[[1,1,1],2],[[2,2],0],[[1000000000,999999999],1]],
 gen=[{"seed":3101,"count":2,"args":[arr(200000,1,1000000000),I(90000,110000)]},
      {"seed":3102,"count":1,"args":[arr(200000,2,2),K(0)]},
      {"seed":3103,"count":1,"args":[choice(200000,[1,2,2,2]),I(1,100)]}],
 cross=[{"seed":301,"count":250,"args":[arrr(1,12,1,9),I(0,6)]},
        {"seed":302,"count":150,"args":[choice_r(1,10,[1,2,3,4]),I(0,4)]}],
 ref="""
    public long countWithKOdd(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private long atMost(int[] nums, int k) {
        if (k < 0) return 0;
        long count = 0;
        int left = 0, odd = 0;
        for (int r = 0; r < nums.length; r++) {
            odd += nums[r] & 1;
            while (odd > k) odd -= nums[left++] & 1;
            count += r - left + 1;
        }
        return count;
    }""",
 brute="""
    public long countWithKOdd(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            int odd = 0;
            for (int j = i; j < nums.length; j++) {
                if (nums[j] % 2 != 0) odd++;
                if (odd == k) count++;
            }
        }
        return count;
    }""")

prob(slug="exactly-k-distinct", stage=4, title="Stretches With Exactly k Different Values", difficulty="Hard",
 whats="The same subtraction, but each at-most window now needs a count map to know how many different values it holds.",
 f=fn("countExactlyKDistinct", "long", ("int[]", "nums"), ("int", "k")),
 statement="""
A birdwatcher logs the species seen each hour. A run of consecutive hours is interesting when exactly `k` different species appear in it.

Count the stretches of consecutive values of `nums` containing exactly `k` distinct values.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^6", "1 <= k <= nums.length"],
 hints=["Counting windows with exactly k different values resists shrinking. Which relaxed version does not?",
        "How do you turn two at-most answers into an exactly answer?",
        "What does the window need so it can tell you how many different values are inside it?"],
 trigger="“Count stretches with exactly k different values” → atMost(k) − atMost(k − 1), each with a count map.",
 examples=[([[1,2,1,3],2],4,"Four stretches use exactly two different values."),
           ([[5,5,5],1],6,"Every stretch uses only the value 5."),
           ([[1,2,3],3],1,"")],
 tests=[[[1],1],[[1],2],[[1,1],1],[[1,2],2],[[1,2,3],1],[[1,1,2,2],2]],
 gen=[{"seed":3201,"count":2,"args":[arr(200000,1,1),K(1)]},
      {"seed":3202,"count":1,"args":[arr(200000,1,1000000),I(1,10)]},
      {"seed":3203,"count":1,"args":[choice(200000,[1,2,3]),I(1,3)]}],
 cross=[{"seed":311,"count":250,"args":[arrr(1,12,1,4),I(1,4)]},
        {"seed":312,"count":150,"args":[choice_r(1,10,[1,2,3,4]),I(1,4)]}],
 ref="""
    public long countExactlyKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private long atMost(int[] nums, int k) {
        if (k <= 0) return 0;
        Map<Integer, Integer> inside = new HashMap<>();
        long count = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            inside.merge(nums[r], 1, Integer::sum);
            while (inside.size() > k) {
                int out = nums[left++];
                if (inside.merge(out, -1, Integer::sum) == 0) inside.remove(out);
            }
            count += r - left + 1;
        }
        return count;
    }""",
 brute="""
    public long countExactlyKDistinct(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            Set<Integer> kinds = new HashSet<>();
            for (int j = i; j < nums.length; j++) {
                kinds.add(nums[j]);
                if (kinds.size() == k) count++;
                else if (kinds.size() > k) break;
            }
        }
        return count;
    }""")

# ============================== Stage 6: window + extra structure ==============================
prob(slug="window-maximums", stage=5, title="Maximum of Every Window", difficulty="Hard",
 whats="A deque of indexes with decreasing values hands you each window's maximum at once: drop smaller values from the back and expired indexes from the front.",
 f=fn("windowMax", "int[]", ("int[]", "nums"), ("int", "k")),
 statement="""
A monitor shows the peak temperature over the last `k` readings, and it has to update once per reading without re-reading the whole window.

Return an array holding the largest value of every window of `k` consecutive values of `nums`, left to right.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["You want each window's largest value without rescanning it. Which values currently inside the window could ever be the answer for a later window?",
        "A new value arrives that is bigger than some of the ones you kept. Are those still worth keeping?",
        "How do you notice that the value you were reporting has slid out of the window?"],
 trigger="“Maximum of every window” → a monotonic deque of indexes whose values decrease.",
 examples=[([[3,1,4,1,5],2],[3,4,4,5],"The larger of each neighbouring pair."),
           ([[7],1],[7],""),
           ([[2,2,2],3],[2],"There is only one window.")],
 tests=[[[1,2],1],[[5,4,3],3],[[-1,-2],2],[[1,3,2],2],[[1000000000,-1000000000],2],[[2,1,2,1],3]],
 gen=[{"seed":3301,"count":2,"args":[arr(200000,-1000000000,1000000000),I(90000,110000)]},
      {"seed":3302,"count":1,"args":[arr(200000,0,1),K(100000)]},
      {"seed":3303,"count":1,"args":[arr(200000,-1000,1000),K(2)]}],
 cross=[{"seed":321,"count":150,"args":[arr(8,-9,9),I(1,8)]},
        {"seed":322,"count":150,"args":[arr(5,0,2),I(1,5)]},
        {"seed":323,"count":100,"args":[arr(1,-3,3),K(1)]}],
 ref="""
    public int[] windowMax(int[] nums, int k) {
        int n = nums.length;
        int[] best = new int[n - k + 1];
        int[] queue = new int[n];                   // indexes, their values decreasing
        int head = 0, tail = 0;
        for (int r = 0; r < n; r++) {
            while (tail > head && nums[queue[tail - 1]] <= nums[r]) tail--;
            queue[tail++] = r;
            if (queue[head] <= r - k) head++;       // the front has slid out of the window
            if (r >= k - 1) best[r - k + 1] = nums[queue[head]];
        }
        return best;
    }""",
 brute="""
    public int[] windowMax(int[] nums, int k) {
        int[] best = new int[nums.length - k + 1];
        for (int i = 0; i + k <= nums.length; i++) {
            int top = nums[i];
            for (int j = i; j < i + k; j++) top = Math.max(top, nums[j]);
            best[i] = top;
        }
        return best;
    }""")

prob(slug="steady-stretch", stage=5, title="Longest Steady Stretch", difficulty="Medium",
 whats="Two deques, one for the maximum and one for the minimum, let a changing window know its own spread.",
 f=fn("longestWithinLimit", "int", ("int[]", "nums"), ("int", "limit")),
 statement="""
A kiln is only certified for a run of readings whose hottest and coldest values differ by no more than `limit`.

Return the length of the longest stretch of consecutive values of `nums` in which the largest and smallest values differ by at most `limit`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "0 <= nums[i] <= 10^9", "0 <= limit <= 10^9"],
 hints=["A window is valid when its spread is small enough. Which two numbers describe that spread?",
        "The previous rung gave you a running maximum for a sliding window. What else do you need here?",
        "When the left edge moves, how do your two structures find out about it?"],
 trigger="“Longest window whose spread is bounded” → one deque for the maximum and one for the minimum.",
 examples=[([[8,2,4,7],4],2,"The pair 4, 7 differs by 3; adding the 2 would make the spread 5."),
           ([[1,1,1],0],3,"Every reading is the same."),
           ([[5,10],2],1,"")],
 tests=[[[1],0],[[1,2],0],[[1,2],1],[[0,1000000000],1000000000],[[3,3,3,3],0],[[1,5,3],2]],
 gen=[{"seed":3401,"count":2,"args":[arr(200000,0,1000000000),K(1000000000)]},
      {"seed":3402,"count":1,"args":[arr(200000,0,1000000000),I(1000000,10000000)]},
      {"seed":3403,"count":1,"args":[arr(200000,0,5),K(0)]}],
 cross=[{"seed":331,"count":250,"args":[arrr(1,10,0,9),I(0,9)]},
        {"seed":332,"count":150,"args":[arrr(1,8,0,3),I(0,3)]}],
 ref="""
    public int longestWithinLimit(int[] nums, int limit) {
        int n = nums.length;
        int[] maxQ = new int[n], minQ = new int[n];
        int maxHead = 0, maxTail = 0, minHead = 0, minTail = 0, left = 0, best = 0;
        for (int r = 0; r < n; r++) {
            while (maxTail > maxHead && nums[maxQ[maxTail - 1]] <= nums[r]) maxTail--;
            maxQ[maxTail++] = r;
            while (minTail > minHead && nums[minQ[minTail - 1]] >= nums[r]) minTail--;
            minQ[minTail++] = r;
            while ((long) nums[maxQ[maxHead]] - nums[minQ[minHead]] > limit) {
                if (maxQ[maxHead] == left) maxHead++;
                if (minQ[minHead] == left) minHead++;
                left++;
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }""",
 brute="""
    public int longestWithinLimit(int[] nums, int limit) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int top = nums[i], bottom = nums[i];
            for (int j = i; j < nums.length; j++) {
                top = Math.max(top, nums[j]);
                bottom = Math.min(bottom, nums[j]);
                if ((long) top - bottom > limit) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }""")

prob(slug="window-medians", stage=5, title="Median of Every Window", difficulty="Hard",
 whats="Two balanced halves of the window give its median, and the hard new part is taking the leaving value back out again.",
 f=fn("windowMedians", "double[]", ("int[]", "nums"), ("int", "k")),
 compare="FLOAT",
 statement="""
A sensor dashboard shows the median of the last `k` readings, because a median ignores the occasional wild spike.

Return an array holding the median of every window of `k` consecutive values of `nums`, left to right. When `k` is even the median is the average of the two middle values.
""", constraints=["1 <= k <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9",
                  "an answer within 10^-5 of the true value is accepted"],
 hints=["The median is about position in sorted order. If you split the window into a lower and an upper half, where does the median sit?",
        "Adding the newly arrived value is easy enough. What makes taking out the value that leaves harder?",
        "For an even window you add the two middle values together. Could that overflow a 32-bit int?"],
 trigger="“Median of every window” → two balanced halves supporting removal as well as insertion.",
 examples=[([[1,3,2,6],2],[2.0,2.5,4.0],"Each pair's two middle values averaged."),
           ([[5,1,3],3],[3.0],"The window sorted is 1, 3, 5."),
           ([[7],1],[7.0],"")],
 tests=[[[1,2],1],[[2,1],2],[[-1,-3],2],[[1000000000,1000000000],2],[[-1000000000,1000000000],2],[[3,3,3],2]],
 # The rescan brute costs about k log k per window, so even n = 1.2 * 10^5 with k around n/2 buries it
 # by a factor of 10^7. This one is kept smaller than the rest of the book because the TreeMap
 # reference has the highest constant factor here and should stay well clear of the time limit.
 gen=[{"seed":3501,"count":1,"args":[arr(120000,-1000000000,1000000000),I(55000,65000)]},
      {"seed":3502,"count":1,"args":[arr(200000,0,10),K(100000)]},
      {"seed":3503,"count":1,"args":[arr(200000,-1000,1000),K(1)]}],
 cross=[{"seed":341,"count":150,"args":[arr(8,-9,9),I(1,8)]},
        {"seed":342,"count":150,"args":[arr(5,0,3),I(1,5)]},
        {"seed":343,"count":100,"args":[arr(2,-5,5),I(1,2)]}],
 ref="""
    public double[] windowMedians(int[] nums, int k) {
        // low holds the smaller half (its largest value on top), high the larger half
        TreeMap<Integer, Integer> low = new TreeMap<>(), high = new TreeMap<>();
        int lowSize = 0, highSize = 0;
        double[] out = new double[nums.length - k + 1];
        for (int r = 0; r < nums.length; r++) {
            if (lowSize == 0 || nums[r] <= low.lastKey()) { low.merge(nums[r], 1, Integer::sum); lowSize++; }
            else { high.merge(nums[r], 1, Integer::sum); highSize++; }
            if (r >= k) {
                int gone = nums[r - k];
                if (!low.isEmpty() && gone <= low.lastKey()) {
                    if (low.merge(gone, -1, Integer::sum) == 0) low.remove(gone);
                    lowSize--;
                } else {
                    if (high.merge(gone, -1, Integer::sum) == 0) high.remove(gone);
                    highSize--;
                }
            }
            while (lowSize > highSize + 1) {
                int top = low.lastKey();
                if (low.merge(top, -1, Integer::sum) == 0) low.remove(top);
                lowSize--;
                high.merge(top, 1, Integer::sum);
                highSize++;
            }
            while (highSize > lowSize) {
                int bottom = high.firstKey();
                if (high.merge(bottom, -1, Integer::sum) == 0) high.remove(bottom);
                highSize--;
                low.merge(bottom, 1, Integer::sum);
                lowSize++;
            }
            if (r >= k - 1)
                out[r - k + 1] = k % 2 == 1 ? low.lastKey()
                        : ((long) low.lastKey() + high.firstKey()) / 2.0;
        }
        return out;
    }""",
 brute="""
    public double[] windowMedians(int[] nums, int k) {
        double[] out = new double[nums.length - k + 1];
        for (int i = 0; i + k <= nums.length; i++) {
            int[] window = Arrays.copyOfRange(nums, i, i + k);
            Arrays.sort(window);
            out[i] = k % 2 == 1 ? window[k / 2]
                    : ((long) window[k / 2 - 1] + window[k / 2]) / 2.0;
        }
        return out;
    }""")


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "sliding-window", "stage": p["stage"], "order": i, "title": p["title"],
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
