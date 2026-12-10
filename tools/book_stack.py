"""Authoring source for the Stack & Monotonic Stack problem book.
Run:  python3 tools/book_stack.py   -> writes problems/stack/NN-slug/{problem.json,statement.md,Solution.java,Brute.java,tests.json}
Every problem has a reference solution AND a brute-force solution; `JudgeCli crosscheck` compares them on random inputs,
and `JudgeCli judge <slug> submit < Brute.java` must *reject* the brute wherever the stack is the point of the rung.
Two rungs are class-style ("design") problems: their single test argument is the list of calls to make.
"""
import json, os, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..", "problems", "stack")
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

def S(n, alpha, **opt):
    return {"kind": "string", "n": n, "alphabet": alpha, **opt}

def Sr(nmin, nmax, alpha):
    return {"kind": "string", "nMin": nmin, "nMax": nmax, "alphabet": alpha}

def choice(n, values):
    return {"kind": "choiceArray", "n": n, "values": values}

def choice_r(nmin, nmax, values):
    return {"kind": "choiceArray", "nMin": nmin, "nMax": nmax, "values": values}

def words(n, length, alpha):
    return {"kind": "wordArray", "n": n, "minLen": length, "maxLen": length, "alphabet": alpha}

def brackets(n, pairs="()[]{}", balanced=0.5):
    return {"kind": "bracketString", "n": n, "pairs": pairs, "balancedProb": balanced}

def brackets_r(nmin, nmax, pairs="()[]{}", balanced=0.5):
    return {"kind": "bracketString", "nMin": nmin, "nMax": nmax, "pairs": pairs, "balancedProb": balanced}

def postfix(depth, ops="+-*/", lo=-9, hi=9):
    return {"kind": "postfixTokens", "maxDepth": depth, "ops": ops, "min": lo, "max": hi}

def path(parts, names=("a", "bin", "usr", "home")):
    return {"kind": "unixPath", "parts": parts, "names": list(names)}

def nested(depth, max_repeat, alpha, cap=100000):
    return {"kind": "nestedRepeat", "depth": depth, "maxRepeat": max_repeat, "alphabet": alpha, "cap": cap}

def expr(terms, ops="+-*/", parens=False, spaces=True, lo=1, hi=99):
    return {"kind": "expression", "terms": terms, "ops": ops, "parens": parens, "spaces": spaces, "min": lo, "max": hi}

def ops(count, ctor, methods, ctor_args=()):
    """methods: list of dicts with name/weight and optional args/needsSize/sizeDelta."""
    return {"kind": "ops", "count": count, "ctor": ctor, "ctorArgs": list(ctor_args), "methods": methods}

# ============================== Stage 1: matching & cancelling ==============================
prob(slug="balanced-brackets", stage=0, title="Balanced Brackets", difficulty="Easy",
 whats="Push every opener; a closer must match the one on top, and nothing may be left over at the end.",
 f=fn("isBalanced", "boolean", ("String", "s")),
 statement="""
A code editor highlights a line when its brackets do not line up. Round, square and curly brackets all have to close in the order they were opened.

Return `true` if every bracket in `s` closes correctly and nothing is left unclosed.
""", constraints=["1 <= s.length <= 10^5", "s consists only of the characters ( ) [ ] { }"],
 hints=["When you meet a closing bracket, which of the openers before it is the only one it could possibly match?",
        "That means you only ever need the most recent unclosed opener. What structure gives you that?",
        "What has to be true once you reach the end of the line?"],
 trigger="“Do these brackets close in the right order?” → push openers and pop on each closer.",
 examples=[(["([]{})"],True,"Every bracket closes the one most recently opened."),
           (["(]"],False,"The square bracket closes a round one."),
           (["(("],False,"Two openers are never closed.")],
 tests=[["("],[")"],["()"],["([)]"],["{}"],["(()"]],
 gen=[{"seed":1101,"count":2,"args":[brackets(100000,balanced=0.5)]},
      {"seed":1102,"count":1,"args":[brackets(100000,balanced=1.0)]},
      {"seed":1103,"count":1,"args":[S(100000,"()[]{}")]}],
 cross=[{"seed":101,"count":250,"args":[brackets_r(2,14,balanced=0.5)]},
        {"seed":102,"count":150,"args":[Sr(1,8,"()[]")]}],
 ref="""
    public boolean isBalanced(String s) {
        char[] stack = new char[s.length()];
        int depth = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(' || c == '[' || c == '{') stack[depth++] = c;
            else {
                if (depth == 0) return false;
                char open = stack[--depth];
                if (c == ')' && open != '(') return false;
                if (c == ']' && open != '[') return false;
                if (c == '}' && open != '{') return false;
            }
        }
        return depth == 0;
    }""",
 brute="""
    public boolean isBalanced(String s) {
        String rest = s;
        while (true) {                              // rub out any pair that is already side by side
            String shorter = rest.replace("()", "").replace("[]", "").replace("{}", "");
            if (shorter.equals(rest)) break;
            rest = shorter;
        }
        return rest.isEmpty();
    }""")

prob(slug="cancel-adjacent-pairs", stage=0, title="Cancel Neighbouring Pairs", difficulty="Easy",
 whats="The stack is the answer itself: push each character, except that an equal top cancels with it instead.",
 f=fn("cancelPairs", "String", ("String", "s")),
 statement="""
A chemistry puzzle removes two identical symbols whenever they end up next to each other, and keeps doing so until no such pair is left. Removing a pair can bring two new neighbours together.

Return the string that remains. The answer does not depend on the order you remove pairs in.
""", constraints=["1 <= s.length <= 10^5", "s consists of lowercase English letters"],
 hints=["After you have decided to keep some characters, which one could the next character cancel with?",
        "When a cancellation happens, what becomes the new last kept character?",
        "Do you ever need to look further back than the most recent kept character?"],
 trigger="“Repeatedly delete neighbouring duplicates” → keep the survivors on a stack.",
 examples=[(["abbaca"],"ca","The two b's go, which puts the a's together, and they go too."),
           (["aa"],"",""),
           (["abc"],"abc","Nothing is ever side by side with its twin.")],
 tests=[["a"],["aa"],["aaa"],["abba"],["aabb"],["abab"]],
 gen=[{"seed":1201,"count":2,"args":[S(100000,"ab")]},
      {"seed":1202,"count":1,"args":[S(100000,"abc")]},
      {"seed":1203,"count":1,"args":[S(100000,"a")]}],
 cross=[{"seed":111,"count":250,"args":[Sr(1,10,"ab")]},
        {"seed":112,"count":150,"args":[Sr(1,8,"abc")]}],
 ref="""
    public String cancelPairs(String s) {
        char[] kept = new char[s.length()];
        int size = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (size > 0 && kept[size - 1] == c) size--;
            else kept[size++] = c;
        }
        return new String(kept, 0, size);
    }""",
 brute="""
    public String cancelPairs(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // delete the first pair you can find, over and over
            changed = false;
            for (int i = 0; i + 1 < rest.length(); i++)
                if (rest.charAt(i) == rest.charAt(i + 1)) {
                    rest.delete(i, i + 2);
                    changed = true;
                    break;
                }
        }
        return rest.toString();
    }""")

prob(slug="star-erases", stage=0, title="Stars Rub Out", difficulty="Easy",
 whats="A star deletes the nearest surviving character to its left, which is exactly the top of the stack.",
 f=fn("applyStars", "String", ("String", "s")),
 statement="""
A note-taking app treats `*` as a rub-out key: it deletes the closest character still standing to its left. If nothing is left to delete, the star is simply discarded.

Return the text that remains once every star has been applied, left to right.
""", constraints=["1 <= s.length <= 10^5", "s consists of lowercase English letters and the character '*'"],
 hints=["A star does not delete the character written just before it in the input, but the nearest one still standing. Why are those different?",
        "Which structure hands you the most recent surviving character?",
        "What should a star do when nothing has survived so far?"],
 trigger="“A delete key applied left to right” → push letters and pop on each delete.",
 examples=[(["leet**cod*e"],"lecoe","The two stars rub out t and e, and the third rubs out d."),
           (["ab*c"],"ac",""),
           (["*ab"],"ab","The first star has nothing to rub out.")],
 tests=[["a*"],["ab*"],["ab**"],["abc*"],["a*b"],["**a"]],
 gen=[{"seed":1301,"count":2,"args":[S(100000,"ab*")]},
      {"seed":1302,"count":1,"args":[S(100000,"abcde*")]},
      {"seed":1303,"count":1,"args":[S(100000,"a***")]}],
 cross=[{"seed":121,"count":250,"args":[Sr(1,10,"ab*")]},
        {"seed":122,"count":150,"args":[Sr(1,8,"abc**")]}],
 ref="""
    public String applyStars(String s) {
        char[] kept = new char[s.length()];
        int size = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '*') {
                if (size > 0) size--;
            } else kept[size++] = c;
        }
        return new String(kept, 0, size);
    }""",
 brute="""
    public String applyStars(String s) {
        StringBuilder rest = new StringBuilder(s);
        while (true) {                              // apply the leftmost star, then start again
            int at = rest.indexOf("*");
            if (at < 0) break;
            if (at == 0) rest.delete(0, 1);
            else rest.delete(at - 1, at + 1);
        }
        return rest.toString();
    }""")

prob(slug="case-pair-cancel", stage=0, title="Cancel Letter and Capital", difficulty="Easy",
 whats="The cancelling rule changes: the top goes when it is the same letter in the other case.",
 f=fn("cancelCasePairs", "String", ("String", "s")),
 statement="""
A proof-reading macro removes two neighbouring copies of the same letter when one is a capital and the other is not, like `a` next to `A`. It repeats until no such neighbours remain, and removing a pair can create a new one.

Return the string that remains. Two copies in the same case do **not** cancel.
""", constraints=["1 <= s.length <= 10^5", "s consists of English letters, upper and lower case"],
 hints=["Which single character could the next one possibly cancel with?",
        "How do you test that two letters are the same letter in different cases?",
        "Two copies in the same case must survive. Does that change the structure you need?"],
 trigger="“Delete neighbours that cancel under some rule” → a stack, with the rule applied against its top.",
 examples=[(["leEeetcode"],"leetcode","The E rubs out the e before it, and what is left has no such pair."),
           (["abBA"],"","B cancels b, which puts A next to a."),
           (["aa"],"aa","Same case, so nothing happens.")],
 tests=[["a"],["aA"],["Aa"],["aAa"],["abBA"],["aAbB"]],
 gen=[{"seed":1401,"count":2,"args":[S(100000,"aAbB")]},
      {"seed":1402,"count":1,"args":[S(100000,"aA")]},
      {"seed":1403,"count":1,"args":[S(100000,"abcABC")]}],
 cross=[{"seed":131,"count":250,"args":[Sr(1,10,"aAbB")]},
        {"seed":132,"count":150,"args":[Sr(1,8,"aAb")]}],
 ref="""
    public String cancelCasePairs(String s) {
        char[] kept = new char[s.length()];
        int size = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (size > 0 && kept[size - 1] != c && Character.toLowerCase(kept[size - 1]) == Character.toLowerCase(c)) size--;
            else kept[size++] = c;
        }
        return new String(kept, 0, size);
    }""",
 brute="""
    public String cancelCasePairs(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i + 1 < rest.length(); i++) {
                char a = rest.charAt(i), b = rest.charAt(i + 1);
                if (a != b && Character.toLowerCase(a) == Character.toLowerCase(b)) {
                    rest.delete(i, i + 2);
                    changed = true;
                    break;
                }
            }
        }
        return rest.toString();
    }""")

prob(slug="min-additions-balance", stage=0, title="Brackets to Add", difficulty="Medium",
 whats="You never need the stack's contents here, only how tall it is, so two counters are enough.",
 f=fn("minAdditions", "int", ("String", "s")),
 statement="""
A template language only has round brackets, and the build fails until they balance. You may insert brackets anywhere you like, but never delete one.

Return the fewest brackets you have to insert to make `s` balanced.
""", constraints=["1 <= s.length <= 10^5", "s consists only of the characters ( and )"],
 hints=["Walk left to right. What does it mean when you meet a closing bracket with no opener waiting for it?",
        "Such a closing bracket can never be matched later. What does it cost?",
        "When you reach the end, what is still waiting, and what does each of those cost?"],
 trigger="“Fewest insertions to balance” → count the closers that arrive too early and the openers left at the end.",
 examples=[(["())"],1,"One opener has to be inserted for the last closing bracket."),
           (["((("],3,""),
           (["()"],0,"")],
 tests=[["("],[")"],["()"],["))(("],["(()"],["()()"]],
 gen=[{"seed":1501,"count":2,"args":[S(100000,"()")]},
      {"seed":1502,"count":1,"args":[brackets(100000,pairs="()",balanced=0.3)]},
      {"seed":1503,"count":1,"args":[S(100000,")")]}],
 cross=[{"seed":141,"count":250,"args":[Sr(1,12,"()")]},
        {"seed":142,"count":150,"args":[brackets_r(2,12,pairs="()",balanced=0.4)]}],
 ref="""
    public int minAdditions(String s) {
        int waiting = 0, needOpeners = 0;           // openers still unclosed, and closers that came too early
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') waiting++;
            else if (waiting > 0) waiting--;
            else needOpeners++;
        }
        return waiting + needOpeners;
    }""",
 brute="""
    public int minAdditions(String s) {
        String rest = s;
        while (true) {                              // whatever survives all cancelling needs a partner each
            String shorter = rest.replace("()", "");
            if (shorter.equals(rest)) break;
            rest = shorter;
        }
        return rest.length();
    }""")

prob(slug="min-removals-balance", stage=0, title="Brackets to Remove", difficulty="Medium",
 whats="Keep the INDEXES of the brackets still unmatched, because at the end those are exactly the ones to delete.",
 f=fn("minRemovals", "String", ("String", "s")),
 statement="""
A comment field mixes letters with round brackets, and the renderer rejects it unless the brackets balance. Letters must all be kept.

Delete as few brackets as possible so that the rest is balanced, and return the result. To make the answer unique: delete a closing bracket at the moment it turns out to have no opener waiting, and at the end delete every opener that is still unmatched.
""", constraints=["1 <= s.length <= 10^5", "s consists of lowercase English letters and the characters ( and )"],
 hints=["Which closing brackets can you tell are doomed the moment you read them?",
        "At the end, which openers are left over, and how would you know where they were?",
        "What do you have to remember about an opener while you are still hoping it gets closed?"],
 trigger="“Delete the fewest brackets to balance” → stack the unmatched openers' indexes and drop stray closers on sight.",
 examples=[(["a)b(c)d"],"ab(c)d","The first closing bracket has no opener waiting, so it goes."),
           (["))(("],"","Every bracket is unmatched."),
           (["(a(b)"],"a(b)","The outer opener is never closed, so it is the one deleted.")],
 tests=[["("],[")"],["()"],["a"],["(a"],["a)"]],
 gen=[{"seed":1601,"count":2,"args":[S(100000,"()ab")]},
      {"seed":1602,"count":1,"args":[S(100000,"(a")]},
      {"seed":1603,"count":1,"args":[S(100000,"()")]}],
 cross=[{"seed":151,"count":250,"args":[Sr(1,12,"()ab")]},
        {"seed":152,"count":150,"args":[Sr(1,8,"()a")]}],
 ref="""
    public String minRemovals(String s) {
        boolean[] drop = new boolean[s.length()];
        int[] openAt = new int[s.length()];
        int depth = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(') openAt[depth++] = i;
            else if (c == ')') {
                if (depth > 0) depth--;
                else drop[i] = true;                // no opener is waiting, so this one can never match
            }
        }
        while (depth > 0) drop[openAt[--depth]] = true;
        StringBuilder out = new StringBuilder(s.length());
        for (int i = 0; i < s.length(); i++) if (!drop[i]) out.append(s.charAt(i));
        return out.toString();
    }""",
 brute="""
    public String minRemovals(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // delete the first stray closer, then start again
            changed = false;
            int depth = 0;
            for (int i = 0; i < rest.length(); i++) {
                char c = rest.charAt(i);
                if (c == '(') depth++;
                else if (c == ')') {
                    if (depth > 0) depth--;
                    else { rest.delete(i, i + 1); changed = true; break; }
                }
            }
        }
        changed = true;
        while (changed) {                           // then the last stray opener, scanning from the right
            changed = false;
            int depth = 0;
            for (int i = rest.length() - 1; i >= 0; i--) {
                char c = rest.charAt(i);
                if (c == ')') depth++;
                else if (c == '(') {
                    if (depth > 0) depth--;
                    else { rest.delete(i, i + 1); changed = true; break; }
                }
            }
        }
        return rest.toString();
    }""")

# ============================== Stage 2: stack as state ==============================
prob(slug="min-stack", stage=1, title="Stack That Knows Its Minimum", difficulty="Medium",
 whats="Store the minimum so far alongside each level, so the smallest value is always one lookup away.",
 d=design("MinStack", [], [("push", "void", [("int", "x")]), ("pop", "void", []),
                            ("top", "int", []), ("getMin", "int", [])]),
 statement="""
A warehouse crane stacks crates and the operator needs to know, at any moment, the lightest crate anywhere in the stack, without unstacking anything.

Implement a stack of integers where `push`, `pop`, `top` and `getMin` all take constant time. `pop`, `top` and `getMin` are only ever called while the stack holds at least one value.
""", constraints=["at most 2 * 10^5 calls in total", "-10^9 <= x <= 10^9",
                  "pop, top and getMin are only called on a non-empty stack"],
 hints=["Scanning the stack on every getMin is easy but slow. What could you work out once, when a value is pushed?",
        "When you push a value, what is the minimum of the stack you have just created?",
        "After a pop, how do you recover the minimum of what is left without looking through it?"],
 trigger="“A stack that also reports an aggregate in constant time” → keep that aggregate per level.",
 examples=[([[["MinStack",[]],["push",[5]],["push",[7]],["getMin",[]],["top",[]],["pop",[]],["getMin",[]]]],
            [None,None,None,5,7,None,5],
            "After pushing 5 and 7 the smallest is still 5, while the top is 7; popping the 7 leaves both at 5."),
           ([[["MinStack",[]],["push",[-3]],["getMin",[]]]],[None,None,-3],"")],
 tests=[[[["MinStack",[]],["push",[1]],["top",[]]]],
        [[["MinStack",[]],["push",[2]],["push",[2]],["pop",[]],["getMin",[]]]],
        [[["MinStack",[]],["push",[3]],["push",[1]],["push",[2]],["getMin",[]],["pop",[]],["getMin",[]]]],
        [[["MinStack",[]],["push",[-1000000000]],["push",[1000000000]],["getMin",[]]]],
        [[["MinStack",[]],["push",[0]],["pop",[]],["push",[5]],["getMin",[]]]]],
 gen=[{"seed":1701,"count":1,"args":[ops(150000,"MinStack",
        [{"name":"push","weight":6,"args":[I(-1000000000,1000000000)],"sizeDelta":1},
         {"name":"pop","weight":1,"needsSize":1,"sizeDelta":-1},
         {"name":"top","weight":1,"needsSize":1},
         {"name":"getMin","weight":4,"needsSize":1}])]},
      {"seed":1702,"count":1,"args":[ops(150000,"MinStack",
        [{"name":"push","weight":8,"args":[I(-5,5)],"sizeDelta":1},
         {"name":"pop","weight":1,"needsSize":1,"sizeDelta":-1},
         {"name":"getMin","weight":6,"needsSize":1}])]}],
 cross=[{"seed":161,"count":250,"args":[ops(12,"MinStack",
        [{"name":"push","weight":4,"args":[I(-9,9)],"sizeDelta":1},
         {"name":"pop","weight":2,"needsSize":1,"sizeDelta":-1},
         {"name":"top","weight":2,"needsSize":1},
         {"name":"getMin","weight":3,"needsSize":1}])]},
        {"seed":162,"count":150,"args":[ops(6,"MinStack",
        [{"name":"push","weight":5,"args":[I(-3,3)],"sizeDelta":1},
         {"name":"pop","weight":1,"needsSize":1,"sizeDelta":-1},
         {"name":"getMin","weight":3,"needsSize":1}])]}],
 ref="""
class MinStack {
    private int[] value = new int[16];
    private int[] smallest = new int[16];           // smallest value at or below this level
    private int size = 0;

    public MinStack() { }

    public void push(int x) {
        if (size == value.length) {
            value = Arrays.copyOf(value, size * 2);
            smallest = Arrays.copyOf(smallest, size * 2);
        }
        value[size] = x;
        smallest[size] = size == 0 ? x : Math.min(x, smallest[size - 1]);
        size++;
    }

    public void pop() { size--; }

    public int top() { return value[size - 1]; }

    public int getMin() { return smallest[size - 1]; }
}""",
 brute="""
class MinStack {
    private final List<Integer> values = new ArrayList<>();

    public MinStack() { }

    public void push(int x) { values.add(x); }

    public void pop() { values.remove(values.size() - 1); }

    public int top() { return values.get(values.size() - 1); }

    public int getMin() {                           // look through everything, every single time
        int best = values.get(0);
        for (int x : values) best = Math.min(best, x);
        return best;
    }
}""")

prob(slug="postfix-eval", stage=1, title="Evaluate Postfix", difficulty="Medium",
 whats="Numbers wait on the stack; an operator takes the two that are waiting and leaves its result in their place.",
 f=fn("evalPostfix", "long", ("String[]", "tokens")),
 statement="""
An old desk calculator takes its input with the operator last: to add two numbers you key in both, then the plus. A longer sum works the same way, each operator acting on the two results most recently produced.

Evaluate `tokens` and return the result. Division truncates toward zero, so `6 / -4` is `-1`, and a division by zero never occurs.
""", constraints=["1 <= tokens.length <= 2 * 10^5",
                  "each token is an operator (+ - * /) or an integer between -10^9 and 10^9",
                  "the token list is a valid postfix expression and every intermediate value fits in a signed 64-bit integer"],
 hints=["When you meet an operator, which two of the numbers you have seen does it act on?",
        "What should happen to the result once an operator has used its two values?",
        "Which value is the left operand and which the right, when you take them back off?"],
 trigger="“Operator comes after its operands” → push numbers, and let each operator pop two.",
 examples=[([["7","3","-","2","*"]],8,"7 − 3 leaves 4, and then 4 × 2."),
           ([["6","-4","/"]],-1,"Division truncates toward zero, so 6 / −4 is −1, not −2."),
           ([["5"]],5,"")],
 tests=[[["3"]],[["1","2","+"]],[["0","5","-"]],[["-7","2","/"]],[["2","3","*","4","+"]],[["1000000000","1000000000","*"]]],
 gen=[{"seed":1801,"count":2,"args":[postfix(17,"+-*/",-99,99)]},
      {"seed":1802,"count":1,"args":[postfix(17,"+-",-1000000,1000000)]},
      {"seed":1803,"count":1,"args":[postfix(16,"*/",-9,9)]}],
 cross=[{"seed":171,"count":250,"args":[postfix(4,"+-*/",-9,9)]},
        {"seed":172,"count":150,"args":[postfix(3,"+-*/",-20,20)]}],
 ref="""
    public long evalPostfix(String[] tokens) {
        long[] stack = new long[tokens.length];
        int size = 0;
        for (String t : tokens) {
            if (t.length() > 1 || Character.isDigit(t.charAt(0))) {
                stack[size++] = Long.parseLong(t);
                continue;
            }
            long right = stack[--size], left = stack[--size];
            stack[size++] = switch (t.charAt(0)) {
                case '+' -> left + right;
                case '-' -> left - right;
                case '*' -> left * right;
                default -> left / right;
            };
        }
        return stack[0];
    }""",
 brute="""
    public long evalPostfix(String[] tokens) {
        List<String> rest = new ArrayList<>(Arrays.asList(tokens));
        while (rest.size() > 1) {                   // reduce the leftmost "number number operator" triple
            for (int i = 2; i < rest.size(); i++) {
                if (!isOperator(rest.get(i)) || isOperator(rest.get(i - 1)) || isOperator(rest.get(i - 2))) continue;
                long left = Long.parseLong(rest.get(i - 2)), right = Long.parseLong(rest.get(i - 1));
                long value = switch (rest.get(i).charAt(0)) {
                    case '+' -> left + right;
                    case '-' -> left - right;
                    case '*' -> left * right;
                    default -> left / right;
                };
                rest.subList(i - 2, i + 1).clear();
                rest.add(i - 2, String.valueOf(value));
                break;
            }
        }
        return Long.parseLong(rest.get(0));
    }

    private boolean isOperator(String t) {
        return t.length() == 1 && !Character.isDigit(t.charAt(0));
    }""")

prob(slug="simplify-path", stage=1, title="Tidy Up a Path", difficulty="Medium",
 whats="Split on the separator and let the pieces drive the stack: a name pushes, a double dot pops.",
 f=fn("simplifyPath", "String", ("String", "path")),
 statement="""
A file browser shows the address of the current folder, and the user has typed one by hand with stray slashes and dot segments in it.

Tidy `path` up and return it. A single `.` means "stay here", `..` means "go to the parent" (and does nothing at the top), repeated slashes count as one, and the result starts with a single `/` and has no trailing slash unless it is the root `/` itself.
""", constraints=["1 <= path.length <= 2 * 10^5", "path starts with /",
                  "path consists of English letters, digits, '.', '_' and '/'"],
 hints=["The slashes split the path into pieces. Which kinds of piece are there, and what should each do?",
        "What does a double dot do when there is nothing above you?",
        "Once you know the surviving folder names in order, how do you build the answer?"],
 trigger="“Resolve .. and . in a path” → split on the separator and push or pop per piece.",
 examples=[(["/a//b/./c/../"],"/a/b","The empty piece and the single dot are ignored, and the double dot undoes c."),
           (["/../"],"/","There is nothing above the root, so the double dot does nothing."),
           (["/x/y/.."],"/x","")],
 tests=[["/"],["/.."],["/."],["/a/"],["//"],["/a/../../b"]],
 gen=[{"seed":1901,"count":2,"args":[path(20000)]},
      {"seed":1902,"count":1,"args":[path(20000,("folder","data"))]},
      {"seed":1903,"count":1,"args":[path(20000,("a",))]}],
 cross=[{"seed":181,"count":250,"args":[path(6)]},
        {"seed":182,"count":150,"args":[path(3,("a","b"))]}],
 ref="""
    public String simplifyPath(String path) {
        String[] pieces = path.split("/");
        String[] stack = new String[pieces.length];
        int depth = 0;
        for (String piece : pieces) {
            if (piece.isEmpty() || piece.equals(".")) continue;
            if (piece.equals("..")) {
                if (depth > 0) depth--;
            } else stack[depth++] = piece;
        }
        if (depth == 0) return "/";
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < depth; i++) out.append('/').append(stack[i]);
        return out.toString();
    }""",
 brute="""
    public String simplifyPath(String path) {
        List<String> pieces = new ArrayList<>(Arrays.asList(path.split("/")));
        boolean changed = true;
        while (changed) {                           // remove the leftmost piece that can be resolved
            changed = false;
            for (int i = 0; i < pieces.size(); i++) {
                String piece = pieces.get(i);
                if (piece.isEmpty() || piece.equals(".")) {
                    pieces.remove(i);
                    changed = true;
                    break;
                }
                if (piece.equals("..")) {
                    if (i > 0) pieces.remove(i - 1);
                    pieces.remove(i > 0 ? i - 1 : i);
                    changed = true;
                    break;
                }
            }
        }
        if (pieces.isEmpty()) return "/";
        return "/" + String.join("/", pieces);
    }""")

prob(slug="asteroid-collisions", stage=1, title="Asteroid Collisions", difficulty="Medium",
 whats="A left-moving rock keeps destroying what is on top of the stack until it meets something it cannot beat.",
 f=fn("collide", "int[]", ("int[]", "asteroids")),
 statement="""
Asteroids drift along one line. The size of each is given by the size of its number, and the sign says which way it travels: positive to the right, negative to the left. Two asteroids only ever meet when one travelling right is followed by one travelling left; the smaller one is destroyed, and if they are the same size both are. Asteroids moving the same way never meet.

Return the asteroids that survive, in order.
""", constraints=["1 <= asteroids.length <= 2 * 10^5", "-1000 <= asteroids[i] <= 1000", "asteroids[i] != 0"],
 hints=["Which pairs of neighbours can actually collide? What does that say about the order you should resolve things in?",
        "A left-mover may survive one collision and then face another. Where does its next opponent come from?",
        "When does a left-mover stop destroying things, and what happens to it then?"],
 trigger="“Neighbours annihilate in a direction” → a stack of survivors, resolved as each new one arrives.",
 examples=[([[5,10,-5]],[5,10],"The −5 is destroyed by the 10; the 5 never meets it."),
           ([[8,-8]],[],"Equal sizes, so both are destroyed."),
           ([[10,2,-5]],[10],"The −5 destroys the 2 and is then destroyed by the 10.")],
 tests=[[[1]],[[-1]],[[1,-1]],[[-1,1]],[[1,1,-2]],[[2,-1,-2]]],
 gen=[{"seed":2001,"count":2,"args":[choice(200000,[-3,-2,-1,1,2,3])]},
      {"seed":2002,"count":1,"args":[choice(200000,[-1,1])]},
      {"seed":2003,"count":1,"args":[choice(200000,[-1000,-500,-1,1,500,1000])]}],
 cross=[{"seed":191,"count":250,"args":[choice_r(1,10,[-3,-2,-1,1,2,3])]},
        {"seed":192,"count":150,"args":[choice_r(1,8,[-2,-1,1,2])]}],
 ref="""
    public int[] collide(int[] asteroids) {
        int[] alive = new int[asteroids.length];
        int size = 0;
        for (int a : asteroids) {
            boolean destroyed = false;
            while (!destroyed && size > 0 && alive[size - 1] > 0 && a < 0) {
                if (alive[size - 1] < -a) size--;              // the one on the stack loses
                else if (alive[size - 1] == -a) { size--; destroyed = true; }
                else destroyed = true;
            }
            if (!destroyed) alive[size++] = a;
        }
        return Arrays.copyOf(alive, size);
    }""",
 brute="""
    public int[] collide(int[] asteroids) {
        List<Integer> rest = new ArrayList<>();
        for (int a : asteroids) rest.add(a);
        boolean changed = true;
        while (changed) {                           // resolve the leftmost collision, then start again
            changed = false;
            for (int i = 0; i + 1 < rest.size(); i++) {
                int left = rest.get(i), right = rest.get(i + 1);
                if (left > 0 && right < 0) {
                    if (left < -right) rest.remove(i);
                    else if (left > -right) rest.remove(i + 1);
                    else rest.subList(i, i + 2).clear();
                    changed = true;
                    break;
                }
            }
        }
        int[] out = new int[rest.size()];
        for (int i = 0; i < out.length; i++) out[i] = rest.get(i);
        return out;
    }""")

prob(slug="decode-repeats", stage=1, title="Decode the Repeats", difficulty="Medium",
 whats="Each bracket level has its own half-built string, so push the one you were building before starting a new level.",
 f=fn("decode", "String", ("String", "s")),
 statement="""
A label printer accepts a shorthand where a number in front of brackets repeats whatever is inside them, and such groups may sit inside one another.

Return the text `s` stands for. For example `3[a]` is three a's, and `2[a3[b]]` repeats "abbb" twice.
""", constraints=["1 <= s.length <= 10^5", "s consists of lowercase English letters, digits and the characters [ ]",
                  "every repeat count is between 1 and 300", "the decoded text is at most 10^5 characters",
                  "the brackets are always balanced and every [ is preceded by a count"],
 hints=["When you reach an opening bracket, what are you about to start building, and what must not be lost?",
        "At the closing bracket you have the inner text and its count. What do you do with the text you set aside?",
        "How do you read a count that has more than one digit?"],
 trigger="“Nested repeat groups” → push the work in progress when a level opens, fold it back when the level closes.",
 examples=[(["3[a]2[bc]"],"aaabcbc","Three a's, then bc twice."),
           (["2[a3[b]]"],"abbbabbb","The inner group makes abbb, and the outer one repeats it."),
           (["ab"],"ab","")],
 tests=[["a"],["1[a]"],["10[a]"],["2[a2[b]]"],["3[z]"],["a2[b]c"]],
 gen=[{"seed":2101,"count":2,"args":[nested(5,9,"abc")]},
      {"seed":2102,"count":1,"args":[nested(3,300,"ab")]},
      {"seed":2103,"count":1,"args":[nested(7,4,"abcde")]}],
 cross=[{"seed":201,"count":250,"args":[nested(3,5,"ab",cap=60)]},
        {"seed":202,"count":150,"args":[nested(2,9,"abc",cap=40)]}],
 ref="""
    public String decode(String s) {
        Deque<StringBuilder> saved = new ArrayDeque<>();
        Deque<Integer> counts = new ArrayDeque<>();
        StringBuilder cur = new StringBuilder();
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) count = count * 10 + (c - '0');
            else if (c == '[') {
                saved.push(cur);
                counts.push(count);
                cur = new StringBuilder();
                count = 0;
            } else if (c == ']') {
                StringBuilder outer = saved.pop();
                int times = counts.pop();
                for (int k = 0; k < times; k++) outer.append(cur);
                cur = outer;
            } else cur.append(c);
        }
        return cur.toString();
    }""",
 brute="""
    public String decode(String s) {
        StringBuilder rest = new StringBuilder(s);
        while (true) {                              // expand an innermost group, then look again
            int open = -1;
            for (int i = 0; i < rest.length(); i++) {
                if (rest.charAt(i) == '[') open = i;
                else if (rest.charAt(i) == ']' && open >= 0) {
                    int from = open;
                    while (from > 0 && Character.isDigit(rest.charAt(from - 1))) from--;
                    int times = Integer.parseInt(rest.substring(from, open));
                    String inside = rest.substring(open + 1, i);
                    StringBuilder grown = new StringBuilder();
                    for (int k = 0; k < times; k++) grown.append(inside);
                    rest.replace(from, i + 1, grown.toString());
                    open = -2;
                    break;
                }
            }
            if (open != -2) break;
        }
        return rest.toString();
    }""")

prob(slug="k-duplicate-removal", stage=1, title="Remove Runs of k", difficulty="Medium",
 whats="A stack level now carries a run length as well as a character, so a run can be spotted the moment it reaches k.",
 f=fn("removeKDuplicates", "String", ("String", "s"), ("int", "k")),
 statement="""
A tile game clears any run of exactly `k` identical tiles sitting side by side, and keeps clearing as long as new runs appear, because closing a gap can put matching tiles together.

Return the tiles that remain. The answer does not depend on which run you clear first.
""", constraints=["1 <= s.length <= 2 * 10^5", "2 <= k <= 10^4", "s consists of lowercase English letters"],
 hints=["Instead of the characters themselves, what would be useful to store about each group of equal neighbours?",
        "When a new character matches the group on top, what changes?",
        "How do you know the moment a run has become long enough to clear?"],
 trigger="“Clear runs of k equal neighbours” → a stack of (character, run length) pairs.",
 examples=[(["aabbbacc",3],"cc","The three b's go, which makes three a's, and those go too."),
           (["abcd",2],"abcd",""),
           (["aaa",3],"","")],
 tests=[["a",2],["aa",2],["aaa",2],["abba",2],["aabb",3],["zzz",3]],
 gen=[{"seed":2201,"count":2,"args":[S(200000,"ab"),K(3)]},
      {"seed":2202,"count":1,"args":[S(200000,"abc"),K(2)]},
      {"seed":2203,"count":1,"args":[S(200000,"a"),I(2,100)]}],
 cross=[{"seed":211,"count":250,"args":[Sr(1,12,"ab"),I(2,4)]},
        {"seed":212,"count":150,"args":[Sr(1,10,"abc"),I(2,3)]}],
 ref="""
    public String removeKDuplicates(String s, int k) {
        char[] letter = new char[s.length()];
        int[] run = new int[s.length()];
        int levels = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (levels > 0 && letter[levels - 1] == c) {
                if (++run[levels - 1] == k) levels--;
            } else {
                letter[levels] = c;
                run[levels++] = 1;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < levels; i++)
            for (int t = 0; t < run[i]; t++) out.append(letter[i]);
        return out.toString();
    }""",
 brute="""
    public String removeKDuplicates(String s, int k) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // clear the leftmost run of k, then start again
            changed = false;
            for (int i = 0; i + k <= rest.length(); i++) {
                boolean same = true;
                for (int j = 1; j < k && same; j++) same = rest.charAt(i + j) == rest.charAt(i);
                if (same) {
                    rest.delete(i, i + k);
                    changed = true;
                    break;
                }
            }
        }
        return rest.toString();
    }""")

prob(slug="bracket-score", stage=1, title="Score the Brackets", difficulty="Medium",
 whats="Push a running score for each level; closing a level folds its score into the level around it.",
 f=fn("bracketScore", "long", ("String", "s")),
 statement="""
A puzzle magazine scores a balanced string of round brackets like this: an empty pair `()` is worth 1, two groups side by side are worth their scores added, and a group wrapped in one more pair of brackets is worth double.

Return the score of `s`, which is always balanced and never empty.
""", constraints=["2 <= s.length <= 10^5", "s consists only of the characters ( and )",
                  "s is balanced"],
 hints=["Every level of nesting has a score of its own. What should happen to it when that level closes?",
        "How do you tell the difference between a pair that is empty and one that wraps something?",
        "What score does a level start out with?"],
 trigger="“Score a nested structure” → one accumulator per level on the stack, folded into the parent on close.",
 examples=[(["()"],1,"A single empty pair."),
           (["(())"],2,"The inner pair scores 1, and wrapping it doubles that."),
           (["(()(()))"],6,"Inside the outer brackets sit a 1 and a 2, giving 3, which the outer pair doubles.")],
 tests=[["()"],["(())"],["()()"],["((()))"],["()(())"],["(()())"]],
 gen=[{"seed":2301,"count":2,"args":[brackets(100000,pairs="()",balanced=1.0)]},
      {"seed":2302,"count":1,"args":[brackets(99998,pairs="()",balanced=1.0)]},
      {"seed":2303,"count":1,"args":[brackets(100000,pairs="()",balanced=1.0)]}],
 cross=[{"seed":221,"count":250,"args":[brackets_r(2,14,pairs="()",balanced=1.0)]},
        {"seed":222,"count":150,"args":[brackets_r(2,8,pairs="()",balanced=1.0)]}],
 ref="""
    public long bracketScore(String s) {
        long[] level = new long[s.length() / 2 + 1];
        int depth = 0;
        level[0] = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') level[++depth] = 0;
            else {
                long inside = level[depth--];
                level[depth] += inside == 0 ? 1 : 2 * inside;
            }
        }
        return level[0];
    }""",
 brute="""
    public long bracketScore(String s) {
        return score(s, 0, s.length() - 1);
    }

    /** Score of the balanced stretch s[from..to], split into its top-level groups. */
    private long score(String s, int from, int to) {
        long total = 0;
        int at = from;
        while (at <= to) {
            int depth = 0, end = at;
            for (int i = at; i <= to; i++) {        // find where this top-level group closes
                depth += s.charAt(i) == '(' ? 1 : -1;
                if (depth == 0) { end = i; break; }
            }
            total += end == at + 1 ? 1 : 2 * score(s, at + 1, end - 1);
            at = end + 1;
        }
        return total;
    }""")


# ============================== Stage 3: monotonic stack: next greater / smaller ==============================
prob(slug="next-greater", stage=2, title="Next Greater Value", difficulty="Medium",
 whats="A stack kept in decreasing order holds the values still waiting for an answer, and one bigger value answers all of them at once.",
 f=fn("nextGreater", "int[]", ("int[]", "nums")),
 statement="""
A trader has a list of daily closing prices and wants, for each day, the first later price that beat it.

For every position, return the first value to its right that is strictly greater, or `-1` if there is none.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Walk left to right. When a new value arrives, which of the earlier positions does it answer?",
        "After it has answered them, are those positions ever needed again?",
        "What order are the still-unanswered values in, and why does that make them cheap to check?"],
 trigger="“First larger value to the right” → a stack of positions still waiting, kept in decreasing order.",
 examples=[([[2,1,3]],[3,3,-1],"The 3 answers both earlier values; nothing beats it."),
           ([[5,4]],[-1,-1],""),
           ([[1,2]],[2,-1],"")],
 tests=[[[1]],[[1,1]],[[2,1]],[[1,2]],[[3,1,2]],[[1,3,2]]],
 gen=[{"seed":2401,"count":2,"args":[arr(200000,5,5)]},
      {"seed":2402,"count":1,"args":[arr(200000,1,3)]},
      {"seed":2403,"count":1,"args":[arr(200000,-1000000000,1000000000)]}],
 cross=[{"seed":231,"count":250,"args":[arrr(1,10,1,5)]},
        {"seed":232,"count":150,"args":[arrr(1,8,1,2)]}],
 ref="""
    public int[] nextGreater(int[] nums) {
        int[] answer = new int[nums.length];
        int[] waiting = new int[nums.length];       // positions whose answer is still unknown
        int size = 0;
        for (int i = 0; i < nums.length; i++) {
            while (size > 0 && nums[waiting[size - 1]] < nums[i]) answer[waiting[--size]] = nums[i];
            waiting[size++] = i;
        }
        while (size > 0) answer[waiting[--size]] = -1;
        return answer;
    }""",
 brute="""
    public int[] nextGreater(int[] nums) {
        int[] answer = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            answer[i] = -1;
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i]) { answer[i] = nums[j]; break; }
        }
        return answer;
    }""")

prob(slug="days-until-warmer", stage=2, title="Days Until It Warms Up", difficulty="Medium",
 whats="Stack the positions rather than the values, so the answer can be a distance instead of a value.",
 f=fn("daysUntilWarmer", "int[]", ("int[]", "temps")),
 statement="""
A weather app shows, for each day in a forecast, how long you have to wait for a warmer day.

For every position, return the number of days until the first strictly warmer temperature, or `0` if no later day is warmer.
""", constraints=["1 <= temps.length <= 2 * 10^5", "-100 <= temps[i] <= 100"],
 hints=["The previous rung reported a value. What do you need to keep on the stack instead, to report a distance?",
        "When a warmer day arrives, how do you work out the wait for each day it settles?",
        "What should be reported for the days still waiting when the forecast runs out?"],
 trigger="“How far to the next larger value” → the same monotonic stack, holding indexes.",
 examples=[([[30,31,29,32]],[1,2,1,0],"Day 0 waits one day, day 1 waits two, day 2 waits one, and the last never warms."),
           ([[50]],[0],""),
           ([[60,50]],[0,0],"")],
 tests=[[[50]],[[50,50]],[[60,50]],[[50,60]],[[40,41,40]],[[45,44,43]]],
 gen=[{"seed":2501,"count":2,"args":[arr(200000,70,70)]},
      {"seed":2502,"count":1,"args":[arr(200000,30,32)]},
      {"seed":2503,"count":1,"args":[arr(200000,-100,100)]}],
 cross=[{"seed":241,"count":250,"args":[arrr(1,10,30,35)]},
        {"seed":242,"count":150,"args":[arrr(1,8,30,31)]}],
 ref="""
    public int[] daysUntilWarmer(int[] temps) {
        int[] wait = new int[temps.length];
        int[] waiting = new int[temps.length];
        int size = 0;
        for (int i = 0; i < temps.length; i++) {
            while (size > 0 && temps[waiting[size - 1]] < temps[i]) {
                int day = waiting[--size];
                wait[day] = i - day;
            }
            waiting[size++] = i;
        }
        return wait;                                // days never answered keep their 0
    }""",
 brute="""
    public int[] daysUntilWarmer(int[] temps) {
        int[] wait = new int[temps.length];
        for (int i = 0; i < temps.length; i++)
            for (int j = i + 1; j < temps.length; j++)
                if (temps[j] > temps[i]) { wait[i] = j - i; break; }
        return wait;
    }""")

prob(slug="next-greater-circular", stage=2, title="Next Greater, Going Round", difficulty="Medium",
 whats="The list wraps, so walk the indexes twice and let the second lap answer whatever the first lap left.",
 f=fn("nextGreaterCircular", "int[]", ("int[]", "nums")),
 statement="""
Stalls stand in a ring at a market, each showing a price. From any stall you can walk round the ring looking for the first stall with a strictly higher price, passing the end and continuing from the start if you need to.

For every position, return the first strictly greater value found walking round the ring, or `-1` if there is none anywhere.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Searching past the end just continues at the beginning. How could you pretend the list is longer than it is?",
        "How many laps do you actually need before you can be sure there is no answer?",
        "On the second lap, should a position be allowed to start waiting again?"],
 trigger="“Next greater in a circular list” → walk 2n indexes with the same stack, pushing only on the first lap.",
 examples=[([[1,2,1]],[2,-1,2],"The last 1 finds the 2 by wrapping round; the 2 finds nothing."),
           ([[3,3]],[-1,-1],""),
           ([[5,4,5]],[-1,5,-1],"Neither 5 is beaten, and the 4 finds the one after it.")],
 tests=[[[1]],[[1,1]],[[2,1]],[[1,2,3]],[[3,2,1]],[[1,5,3,6,2]]],
 gen=[{"seed":2601,"count":2,"args":[arr(200000,5,5)]},
      {"seed":2602,"count":1,"args":[arr(200000,1,3)]},
      {"seed":2603,"count":1,"args":[arr(200000,-1000000000,1000000000)]}],
 cross=[{"seed":251,"count":250,"args":[arrr(1,10,1,5)]},
        {"seed":252,"count":150,"args":[arrr(1,8,1,2)]}],
 ref="""
    public int[] nextGreaterCircular(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        Arrays.fill(answer, -1);
        int[] waiting = new int[n];
        int size = 0;
        for (int step = 0; step < 2 * n; step++) {
            int i = step % n;
            while (size > 0 && nums[waiting[size - 1]] < nums[i]) answer[waiting[--size]] = nums[i];
            if (step < n) waiting[size++] = i;      // only the first lap adds new positions
        }
        return answer;
    }""",
 brute="""
    public int[] nextGreaterCircular(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        for (int i = 0; i < n; i++) {
            answer[i] = -1;
            for (int step = 1; step < n; step++) {
                int j = (i + step) % n;
                if (nums[j] > nums[i]) { answer[i] = nums[j]; break; }
            }
        }
        return answer;
    }""")

prob(slug="stock-span", stage=2, title="Price Span", difficulty="Medium",
 whats="Each level carries the span it already accounted for, so popping a level absorbs its span into the new one.",
 d=design("StockSpanner", [], [("next", "int", [("int", "price")])]),
 statement="""
A trading screen reports, for each new daily price, the span: how many days up to and including today the price has been no higher than today's.

Implement `next`, which takes today's price and returns today's span. Prices arrive one per call, in order.
""", constraints=["at most 2 * 10^5 calls to next", "1 <= price <= 10^5"],
 hints=["Walking back over every earlier price works, but what does it repeat each time?",
        "If an earlier price is no higher than today's, can it ever be the day that stops a future span?",
        "When you discard such a day, what do you lose unless you carry something extra with it?"],
 trigger="“How far back does a run of smaller values reach?” → a stack where each level carries its own span.",
 examples=[([[["StockSpanner",[]],["next",[100]],["next",[80]],["next",[60]],["next",[70]],["next",[60]],["next",[75]],["next",[85]]]],
            [None,1,1,1,2,1,4,6],
            "The 75 covers itself, the 60 and the 70 and the 60 before it, so its span is 4."),
           ([[["StockSpanner",[]],["next",[5]],["next",[5]]]],[None,1,2],"An equal price still counts, so the second span is 2.")],
 tests=[[[["StockSpanner",[]],["next",[1]]]],
        [[["StockSpanner",[]],["next",[2]],["next",[1]]]],
        [[["StockSpanner",[]],["next",[1]],["next",[2]]]],
        [[["StockSpanner",[]],["next",[3]],["next",[3]],["next",[3]]]],
        [[["StockSpanner",[]],["next",[100000]],["next",[1]],["next",[100000]]]]],
 gen=[{"seed":2701,"count":1,"args":[ops(150000,"StockSpanner",
        [{"name":"next","weight":1,"args":[I(100,100)]}])]},
      {"seed":2702,"count":1,"args":[ops(150000,"StockSpanner",
        [{"name":"next","weight":1,"args":[I(1,100000)]}])]},
      {"seed":2703,"count":1,"args":[ops(150000,"StockSpanner",
        [{"name":"next","weight":1,"args":[I(1,3)]}])]}],
 cross=[{"seed":261,"count":250,"args":[ops(12,"StockSpanner",
        [{"name":"next","weight":1,"args":[I(1,9)]}])]},
        {"seed":262,"count":150,"args":[ops(8,"StockSpanner",
        [{"name":"next","weight":1,"args":[I(1,3)]}])]}],
 ref="""
class StockSpanner {
    private int[] price = new int[16];
    private int[] span = new int[16];
    private int size = 0;

    public StockSpanner() { }

    public int next(int today) {
        int covered = 1;
        while (size > 0 && price[size - 1] <= today) covered += span[--size];   // absorb what that day covered
        if (size == price.length) {
            price = Arrays.copyOf(price, size * 2);
            span = Arrays.copyOf(span, size * 2);
        }
        price[size] = today;
        span[size++] = covered;
        return covered;
    }
}""",
 brute="""
class StockSpanner {
    private final List<Integer> prices = new ArrayList<>();

    public StockSpanner() { }

    public int next(int today) {
        prices.add(today);
        int covered = 0;
        for (int i = prices.size() - 1; i >= 0; i--) {   // walk all the way back, every single call
            if (prices.get(i) > today) break;
            covered++;
        }
        return covered;
    }
}""")

prob(slug="smallest-after-removals", stage=2, title="Smallest Number After Removals", difficulty="Medium",
 whats="Keep the kept digits increasing: whenever a digit is smaller than the one before it, that earlier digit is worth deleting.",
 f=fn("removeKDigits", "String", ("String", "num"), ("int", "k")),
 statement="""
A ticket code is a long row of digits, and a machine may rub out exactly `k` of them. The remaining digits stay in order and are read as a number.

Return the smallest number obtainable, written without leading zeros, or `"0"` if nothing is left. The digits of `num` may themselves start with zeros.
""", constraints=["1 <= num.length <= 2 * 10^5", "num consists of digits", "0 <= k <= num.length"],
 hints=["Compare two neighbouring digits where the left one is bigger. Which of the two is better to rub out, and why?",
        "After rubbing one out, could that create a new pair worth looking at, further left?",
        "If you still have rubbings left once the digits are in increasing order, where should they go?"],
 trigger="“Smallest result after deleting k items, order kept” → a stack kept increasing, popped while deletions remain.",
 examples=[(["54321",2],"321","Rubbing out the 5 and then the 4 leaves the smallest possible."),
           (["10200",1],"200","Rubbing out the 1 leaves 0200, which reads as 200."),
           (["112",1],"11","The digits already increase, so the last one goes.")],
 tests=[["1",1],["10",1],["10",2],["100",1],["9",0],["1234",2]],
 gen=[{"seed":2801,"count":2,"args":[S(200000,"0123456789"),I(90000,110000)]},
      {"seed":2802,"count":1,"args":[S(200000,"987654321"),I(90000,110000)]},
      {"seed":2803,"count":1,"args":[S(200000,"0123456789"),K(1)]}],
 cross=[{"seed":271,"count":250,"args":[S(8,"0123456789"),I(0,8)]},
        {"seed":272,"count":150,"args":[S(5,"987"),I(0,5)]}],
 ref="""
    public String removeKDigits(String num, int k) {
        char[] kept = new char[num.length()];
        int size = 0, left = k;
        for (int i = 0; i < num.length(); i++) {
            char c = num.charAt(i);
            while (left > 0 && size > 0 && kept[size - 1] > c) { size--; left--; }
            kept[size++] = c;
        }
        size -= left;                               // still have rubbings: take them off the end
        int from = 0;
        while (from < size - 1 && kept[from] == '0') from++;
        return size <= 0 ? "0" : new String(kept, from, size - from);
    }""",
 brute="""
    public String removeKDigits(String num, int k) {
        StringBuilder rest = new StringBuilder(num);
        for (int done = 0; done < k; done++) {      // each round, rub out the first digit bigger than its right neighbour
            int at = rest.length() - 1;
            for (int i = 0; i + 1 < rest.length(); i++)
                if (rest.charAt(i) > rest.charAt(i + 1)) { at = i; break; }
            rest.delete(at, at + 1);
        }
        int from = 0;
        while (from < rest.length() - 1 && rest.charAt(from) == '0') from++;
        return rest.length() == 0 ? "0" : rest.substring(from);
    }""")

prob(slug="car-fleets", stage=2, title="How Many Fleets Arrive", difficulty="Medium",
 whats="Work backwards from the finish: a car that would arrive no later than the one ahead never passes it, so it joins that fleet.",
 f=fn("carFleets", "int", ("int", "target"), ("int[]", "position"), ("int[]", "speed")),
 statement="""
Cars drive along a one-way road towards a finish line at `target`, each from its own starting point and at its own steady speed. A car that catches the one ahead cannot pass; it slows to that car's speed and the two travel on as a fleet, which counts as one arrival. A car catching a fleet joins it.

Return how many fleets reach the finish. All starting positions are different.
""", constraints=["1 <= position.length == speed.length <= 10^5",
                  "0 <= position[i] < target <= 10^6", "1 <= speed[i] <= 10^6",
                  "the starting positions are all different"],
 hints=["Which car's journey is settled no matter what happens behind it?",
        "For two cars, how do you decide whether the one behind catches the one in front before the finish?",
        "Comparing times means comparing two fractions. How do you do that exactly, without floating point?"],
 trigger="“Who catches whom before a finish line” → sort from the finish backwards and compare arrival times.",
 examples=[([10,[2,6],[4,1]],1,"The quick car at 2 catches the slow one at 6 before the finish, so they arrive together."),
           ([10,[0,5],[1,1]],2,"Same speed, so the gap never closes."),
           ([10,[9]],1,"") if False else ([10,[9],[1]],1,"")],
 tests=[[5,[0],[1]],[10,[0,1],[1,1]],[10,[0,1],[10,1]],[100,[0,50],[1,1]],[10,[1,2,3],[1,1,1]],[10,[1,2,3],[9,1,1]]],
 gen=[{"seed":2901,"count":2,"args":[K(1000000),arr(100000,0,999999,distinct=True),arr(100000,1,1000000)]},
      {"seed":2902,"count":1,"args":[K(1000000),arr(100000,0,999999,distinct=True),arr(100000,1,1)]},
      {"seed":2903,"count":1,"args":[K(1000000),arr(100000,0,999999,distinct=True),arr(100000,999999,1000000)]}],
 cross=[{"seed":281,"count":250,"args":[K(100),arr(6,0,99,distinct=True),arr(6,1,20)]},
        {"seed":282,"count":150,"args":[K(50),arr(4,0,49,distinct=True),arr(4,1,5)]}],
 ref="""
    public int carFleets(int target, int[] position, int[] speed) {
        int n = position.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> position[b] - position[a]);   // nearest the finish first
        int fleets = 0;
        long leadGap = 0, leadSpeed = 1;                           // arrival time of the fleet ahead, as a fraction
        for (int k = 0; k < n; k++) {
            int i = order[k];
            long gap = target - position[i], sp = speed[i];
            // this car catches the fleet ahead when gap / sp <= leadGap / leadSpeed
            if (fleets > 0 && gap * leadSpeed <= leadGap * sp) continue;
            fleets++;
            leadGap = gap;
            leadSpeed = sp;
        }
        return fleets;
    }""",
 brute="""
    public int carFleets(int target, int[] position, int[] speed) {
        int n = position.length, fleets = 0;
        for (int i = 0; i < n; i++) {
            // a car leads a fleet when it is slower to arrive than every car ahead of it
            boolean leads = true;
            for (int j = 0; j < n && leads; j++) {
                if (position[j] <= position[i]) continue;          // not ahead
                long gapI = target - position[i], gapJ = target - position[j];
                if (gapI * speed[j] <= gapJ * speed[i]) leads = false;
            }
            if (leads) fleets++;
        }
        return fleets;
    }""")

# ============================== Stage 4: contribution of each element ==============================
prob(slug="largest-rectangle", stage=3, title="Largest Rectangle in a Skyline", difficulty="Hard",
 whats="Stop asking about rectangles and ask about bars: each one reaches out until a strictly smaller bar stops it.",
 f=fn("largestRectangle", "long", ("int[]", "heights")),
 statement="""
A skyline is drawn as touching bars of equal width and given heights. You want the largest rectangle that fits entirely inside the drawing.

Return its area, treating each bar as one unit wide.
""", constraints=["1 <= heights.length <= 2 * 10^5", "0 <= heights[i] <= 10^9"],
 hints=["Every candidate rectangle has some height. Which bar decides it?",
        "For one bar, how far left and right can a rectangle of exactly that height stretch?",
        "As you sweep left to right, which earlier bars could still be extended, and what order are their heights in?"],
 trigger="“Largest rectangle under a skyline” → for each bar find the nearer smaller bar on each side with a stack.",
 examples=[([[2,4,3,1]],6,"Height 3 across the two middle bars, or height 2 across the first three, both give 6."),
           ([[5]],5,""),
           ([[0,0]],0,"")],
 tests=[[[1]],[[0]],[[1,1]],[[2,0,2]],[[1,2,3,4,5]],[[4,2,0,3,2,5]]],
 gen=[{"seed":3001,"count":2,"args":[arr(200000,5,5)]},
      {"seed":3002,"count":1,"args":[arr(200000,0,2)]},
      {"seed":3003,"count":1,"args":[arr(200000,0,1000000000)]}],
 cross=[{"seed":291,"count":250,"args":[arrr(1,10,0,6)]},
        {"seed":292,"count":150,"args":[arrr(1,8,0,2)]}],
 ref="""
    public long largestRectangle(int[] heights) {
        int n = heights.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int h = i == n ? -1 : heights[i];       // a sentinel shorter than everything flushes the stack
            while (size > 0 && heights[stack[size - 1]] >= h) {
                int bar = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                best = Math.max(best, (long) heights[bar] * (i - left - 1));
            }
            stack[size++] = i;
        }
        return best;
    }""",
 brute="""
    public long largestRectangle(int[] heights) {
        long best = 0;
        for (int i = 0; i < heights.length; i++) {  // spread out from every bar at its own height
            int left = i, right = i;
            while (left > 0 && heights[left - 1] >= heights[i]) left--;
            while (right + 1 < heights.length && heights[right + 1] >= heights[i]) right++;
            best = Math.max(best, (long) heights[i] * (right - left + 1));
        }
        return best;
    }""")

prob(slug="maximal-rectangle", stage=3, title="Largest Block of Ones", difficulty="Hard",
 whats="Every row is the floor of a skyline made of the ones standing on it, so the previous rung solves each row.",
 f=fn("maximalRectangle", "int", ("char[][]", "grid")),
 statement="""
A warehouse floor plan is drawn as a grid of free (`1`) and blocked (`0`) squares. You want the largest rectangle of free squares.

Return its area, or `0` if the grid has no free square.
""", constraints=["1 <= rows, cols <= 200", "each entry is the character '0' or '1'"],
 hints=["Fix the bottom edge of the rectangle at some row. What does the shape above that row look like?",
        "For one column, how tall is the run of ones ending at this row, and how do you update it for the next row?",
        "Once each row gives you a set of heights, which problem have you already solved?"],
 trigger="“Largest rectangle of equal cells in a grid” → build per-row heights and run the skyline rung on each.",
 examples=[([["101","111","011"]],4,"The two-by-two block in the bottom-right corner."),
           ([["0"]],0,""),
           ([["11"]],2,"")],
 tests=[[["1"]],[["0"]],[["11","11"]],[["10","01"]],[["111"]],[["1","1","1"]]],
 gen=[{"seed":3101,"count":2,"args":[words(200,200,"01")]},
      {"seed":3102,"count":1,"args":[words(200,200,"1")]},
      {"seed":3103,"count":1,"args":[words(200,200,"0011")]}],
 cross=[{"seed":301,"count":250,"args":[words(4,5,"01")]},
        {"seed":302,"count":150,"args":[words(3,3,"011")]}],
 ref="""
    public int maximalRectangle(char[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] heights = new int[cols];
        long best = 0;
        for (char[] row : grid) {
            for (int c = 0; c < cols; c++) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            best = Math.max(best, skyline(heights));
        }
        return (int) best;
    }

    /** Largest rectangle under these heights, exactly as in the previous rung. */
    private long skyline(int[] heights) {
        int n = heights.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int h = i == n ? -1 : heights[i];
            while (size > 0 && heights[stack[size - 1]] >= h) {
                int bar = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                best = Math.max(best, (long) heights[bar] * (i - left - 1));
            }
            stack[size++] = i;
        }
        return best;
    }""",
 brute="""
    public int maximalRectangle(char[][] grid) {
        int rows = grid.length, cols = grid[0].length, best = 0;
        for (int top = 0; top < rows; top++)
            for (int left = 0; left < cols; left++) {
                if (grid[top][left] != '1') continue;
                for (int bottom = top; bottom < rows; bottom++)
                    for (int right = left; right < cols; right++) {
                        boolean allFree = true;     // check every square of this rectangle
                        for (int r = top; r <= bottom && allFree; r++)
                            for (int c = left; c <= right && allFree; c++)
                                if (grid[r][c] != '1') allFree = false;
                        if (!allFree) break;
                        best = Math.max(best, (bottom - top + 1) * (right - left + 1));
                    }
            }
        return best;
    }""")

prob(slug="sum-of-minimums", stage=3, title="Add Up Every Minimum", difficulty="Hard",
 whats="Count each element's contribution: it is the minimum of exactly (steps it owns on the left) times (steps on the right) stretches.",
 f=fn("sumSubarrayMins", "long", ("int[]", "nums")),
 statement="""
A quality report takes every run of consecutive readings, notes the worst reading in each run, and adds all those worst readings up.

Return that total over all non-empty runs of consecutive values of `nums`. To avoid counting a run twice when readings tie, treat a value as owning the stretch reaching back past strictly larger values and forward past larger-or-equal ones.
""", constraints=["1 <= nums.length <= 2 * 10^5", "1 <= nums[i] <= 10^4",
                  "the answer fits in a signed 64-bit integer"],
 hints=["Instead of asking each run for its minimum, ask each value how many runs it is the minimum of.",
        "How far can a run stretch on either side of a value before something smaller appears?",
        "Two equal values would both claim the same run. How do you break that tie exactly once?"],
 trigger="“Add up an extreme over all subarrays” → count how many subarrays each element is the extreme of.",
 examples=[([[3,1,2]],9,"The six runs have minimums 3, 1, 2, 1, 1 and 1."),
           ([[2,2]],6,"Both single runs give 2, and the pair gives 2 as well."),
           ([[5]],5,"")],
 tests=[[[1]],[[1,1]],[[2,1]],[[1,2]],[[1,1,1]],[[10000,10000]]],
 gen=[{"seed":3201,"count":2,"args":[arr(200000,1,10000)]},
      {"seed":3202,"count":1,"args":[arr(200000,1,1)]},
      {"seed":3203,"count":1,"args":[arr(200000,1,3)]}],
 cross=[{"seed":311,"count":250,"args":[arrr(1,10,1,6)]},
        {"seed":312,"count":150,"args":[arrr(1,8,1,2)]}],
 ref="""
    public long sumSubarrayMins(int[] nums) {
        int n = nums.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long total = 0;
        for (int i = 0; i <= n; i++) {
            // strictly smaller on the way in, so equal values are settled by the later one only
            while (size > 0 && (i == n || nums[stack[size - 1]] > nums[i])) {
                int at = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                total += (long) nums[at] * (at - left) * (i - at);
            }
            if (i < n) stack[size++] = i;
        }
        return total;
    }""",
 brute="""
    public long sumSubarrayMins(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int smallest = nums[i];
            for (int j = i; j < nums.length; j++) {
                smallest = Math.min(smallest, nums[j]);
                total += smallest;
            }
        }
        return total;
    }""")

prob(slug="sum-of-ranges", stage=3, title="Add Up Every Spread", difficulty="Medium",
 whats="One answer made of two: the same contribution count run once for maxima and once for minima, then subtracted.",
 f=fn("sumSubarrayRanges", "long", ("int[]", "nums")),
 statement="""
A lab takes every run of consecutive measurements, works out its spread — the largest value minus the smallest — and adds all those spreads together.

Return that total over all non-empty runs of consecutive values of `nums`. A run of one value has spread `0`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^4 <= nums[i] <= 10^4",
                  "the answer fits in a signed 64-bit integer"],
 hints=["The spread of a run is one extreme minus the other. Can you deal with the two extremes separately?",
        "Which quantity does the previous rung already give you?",
        "What has to change in that method to total the maxima instead of the minima?"],
 trigger="“Add up a difference of extremes over all subarrays” → total the maxima and the minima separately.",
 examples=[([[1,3,2]],5,"The three single runs give 0, then 2, 1 and 2."),
           ([[4,4]],0,"Every run is flat."),
           ([[1,2,3]],4,"")],
 tests=[[[1]],[[1,1]],[[5,1]],[[1,2,3]],[[-10000,10000]],[[0,0,0]]],
 gen=[{"seed":3301,"count":2,"args":[arr(200000,-10000,10000)]},
      {"seed":3302,"count":1,"args":[arr(200000,0,0)]},
      {"seed":3303,"count":1,"args":[arr(200000,1,3)]}],
 cross=[{"seed":321,"count":250,"args":[arrr(1,10,-6,6)]},
        {"seed":322,"count":150,"args":[arrr(1,8,-2,2)]}],
 ref="""
    public long sumSubarrayRanges(int[] nums) {
        return total(nums, true) - total(nums, false);
    }

    /** Sum over all runs of the largest value, or of the smallest when maxima is false. */
    private long total(int[] nums, boolean maxima) {
        int n = nums.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long sum = 0;
        for (int i = 0; i <= n; i++) {
            while (size > 0 && (i == n
                    || (maxima ? nums[stack[size - 1]] < nums[i] : nums[stack[size - 1]] > nums[i]))) {
                int at = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                sum += (long) nums[at] * (at - left) * (i - at);
            }
            if (i < n) stack[size++] = i;
        }
        return sum;
    }""",
 brute="""
    public long sumSubarrayRanges(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int smallest = nums[i], largest = nums[i];
            for (int j = i; j < nums.length; j++) {
                smallest = Math.min(smallest, nums[j]);
                largest = Math.max(largest, nums[j]);
                total += largest - smallest;
            }
        }
        return total;
    }""")

prob(slug="pattern-132", stage=3, title="The Middle-Value Pattern", difficulty="Medium",
 whats="Sweep from the right so the best possible middle value is whatever the stack last discarded.",
 f=fn("has132", "boolean", ("int[]", "nums")),
 statement="""
An analyst looks for a particular shape in a series: three positions, in order, where the first value is the smallest, the second is the largest, and the third sits strictly between them.

Return `true` if `nums` contains positions `i < j < k` with `nums[i] < nums[k] < nums[j]`.
""", constraints=["1 <= nums.length <= 2 * 10^5", "-10^9 <= nums[i] <= 10^9"],
 hints=["Try fixing the middle position. What would you then want to know about the values on each side of it?",
        "Sweeping from the right instead, which value would make the best third position for a future second one?",
        "When a value is discarded from the stack because something bigger arrived, what does it become a candidate for?"],
 trigger="“Find a three-value order pattern” → sweep from the far end with a stack, remembering the best discarded value.",
 examples=[([[3,1,4,2]],True,"1 then 4 then 2: the last value sits between the other two."),
           ([[1,2,3,4]],False,"The values only ever rise."),
           ([[3,2,1]],False,"")],
 tests=[[[1]],[[1,2]],[[2,1]],[[1,3,2]],[[3,3,3]],[[1,0,1,0]]],
 gen=[{"seed":3401,"count":2,"args":[arr(200000,1,200000,sorted=True)]},
      {"seed":3402,"count":1,"args":[arr(200000,5,5)]},
      {"seed":3403,"count":1,"args":[arr(200000,-1000000000,1000000000)]}],
 cross=[{"seed":331,"count":250,"args":[arrr(1,10,1,6)]},
        {"seed":332,"count":150,"args":[arrr(1,9,1,3)]}],
 ref="""
    public boolean has132(int[] nums) {
        int[] stack = new int[nums.length];
        int size = 0;
        long middle = Long.MIN_VALUE;               // best third value found so far, sweeping from the right
        for (int i = nums.length - 1; i >= 0; i--) {
            if (nums[i] < middle) return true;
            while (size > 0 && stack[size - 1] < nums[i]) middle = stack[--size];
            stack[size++] = nums[i];
        }
        return false;
    }""",
 brute="""
    public boolean has132(int[] nums) {
        for (int j = 0; j < nums.length; j++) {
            int smallest = Integer.MAX_VALUE;
            for (int i = 0; i < j; i++) smallest = Math.min(smallest, nums[i]);
            for (int k = j + 1; k < nums.length; k++)
                if (smallest < nums[k] && nums[k] < nums[j]) return true;
        }
        return false;
    }""")

# ============================== Stage 5: expression parsing ==============================
prob(slug="calculator-flat", stage=4, title="Calculator Without Brackets", difficulty="Medium",
 whats="Times and divide bind tighter, so apply them to the term you are building and only push finished terms.",
 f=fn("calculate", "long", ("String", "expr")),
 statement="""
A pocket calculator reads a whole expression at once and respects the usual precedence: multiplication and division before addition and subtraction. There are no brackets.

Return the value of `expr`. Division truncates toward zero, spaces may appear anywhere, and every number is a non-negative integer.
""", constraints=["1 <= expr.length <= 2 * 10^5",
                  "expr holds non-negative integers, the operators + - * / and spaces",
                  "expr is a valid expression, no division by zero occurs, and every intermediate value fits in a signed 64-bit integer"],
 hints=["Reading left to right, when can you be sure a part of the sum is finished and will not change?",
        "A times or divide applies to something you have just read, not to everything so far. To what, exactly?",
        "What is left to do once you reach the end of the expression?"],
 trigger="“Precedence without brackets” → carry the current term, fold it into the total when a + or − arrives.",
 examples=[(["3+2*2"],7,"The multiplication happens first."),
           ([" 10 / 3 "],3,"Division truncates toward zero, and the spaces are ignored."),
           (["7-2*3"],1,"")],
 tests=[["1"],["1+1"],["2*3*4"],["10/3/2"],["0-5"],["8/ 3"]],
 gen=[{"seed":3501,"count":2,"args":[expr(20000,"+-*/",parens=False,spaces=True)]},
      {"seed":3502,"count":1,"args":[expr(20000,"*/",parens=False,spaces=True)]},
      {"seed":3503,"count":1,"args":[expr(20000,"+-",parens=False,spaces=False)]}],
 cross=[{"seed":341,"count":250,"args":[expr(5,"+-*/",parens=False,spaces=True)]},
        {"seed":342,"count":150,"args":[expr(3,"+-*/",parens=False,spaces=False)]}],
 ref="""
    public long calculate(String expr) {
        long total = 0, term = 0;
        char pending = '+';
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (Character.isDigit(c)) {
                long value = 0;
                while (i < expr.length() && Character.isDigit(expr.charAt(i))) value = value * 10 + (expr.charAt(i++) - '0');
                i--;
                switch (pending) {
                    case '+' -> { total += term; term = value; }
                    case '-' -> { total += term; term = -value; }
                    case '*' -> term *= value;
                    default -> term /= value;
                }
            } else if (c != ' ') pending = c;
        }
        return total + term;
    }""",
 brute="""
    public long calculate(String expr) {
        List<String> tokens = new ArrayList<>();
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (c == ' ') continue;
            if (!Character.isDigit(c)) { tokens.add(String.valueOf(c)); continue; }
            int from = i;
            while (i < expr.length() && Character.isDigit(expr.charAt(i))) i++;
            tokens.add(expr.substring(from, i));
            i--;
        }
        for (int pass = 0; pass < 2; pass++) {      // first every * and /, then every + and -
            String wanted = pass == 0 ? "*/" : "+-";
            int at = 1;
            while (at < tokens.size()) {
                String op = tokens.get(at);
                if (op.length() == 1 && wanted.indexOf(op.charAt(0)) >= 0) {
                    long left = Long.parseLong(tokens.get(at - 1)), right = Long.parseLong(tokens.get(at + 1));
                    long value = switch (op.charAt(0)) {
                        case '*' -> left * right;
                        case '/' -> left / right;
                        case '+' -> left + right;
                        default -> left - right;
                    };
                    tokens.subList(at - 1, at + 2).clear();
                    tokens.add(at - 1, String.valueOf(value));
                } else at += 2;
            }
        }
        return Long.parseLong(tokens.get(0));
    }""")

prob(slug="calculator-parens", stage=4, title="Calculator With Brackets", difficulty="Hard",
 whats="A bracket starts a fresh sum, so push the total and the sign in front of it and fold them back when it closes.",
 f=fn("calculateWithParens", "long", ("String", "expr")),
 statement="""
The same calculator now accepts brackets, and a minus sign may appear in front of a number or a bracket as well as between two of them.

Return the value of `expr`, which uses only addition, subtraction and brackets. Spaces may appear anywhere and every number is a non-negative integer.
""", constraints=["1 <= expr.length <= 2 * 10^5",
                  "expr holds non-negative integers, the operators + and -, brackets and spaces",
                  "expr is a valid expression and every intermediate value fits in a signed 64-bit integer"],
 hints=["Inside a pair of brackets the work looks exactly like a smaller version of the whole problem. What do you need to set aside before starting it?",
        "The sign in front of a bracket applies to everything inside it. Where should that sign be kept?",
        "What do you do with the running total the moment a bracket closes?"],
 trigger="“Brackets and signs” → push the running total and the sign on open, fold them back on close.",
 examples=[(["1+(2-3)"],0,"The bracket is −1, which cancels the 1."),
           (["-(4+5)"],-9,"The minus applies to the whole bracket."),
           (["2-(3-(4))"],3,"The inner bracket is 4, so the outer one is −1, and 2 − (−1) is 3.")],
 tests=[["1"],["-1"],["(1)"],["1-(2+3)"],["((5))"],["-(1-2)"]],
 gen=[{"seed":3601,"count":2,"args":[expr(20000,"+-",parens=True,spaces=True)]},
      {"seed":3602,"count":1,"args":[expr(20000,"+-",parens=True,spaces=False)]},
      {"seed":3603,"count":1,"args":[expr(20000,"+",parens=True,spaces=True)]}],
 cross=[{"seed":351,"count":250,"args":[expr(5,"+-",parens=True,spaces=True)]},
        {"seed":352,"count":150,"args":[expr(3,"+-",parens=True,spaces=False)]}],
 ref="""
    public long calculateWithParens(String expr) {
        long[] savedTotal = new long[expr.length() + 1];
        int[] savedSign = new int[expr.length() + 1];
        int depth = 0;
        long total = 0;
        int sign = 1;
        for (int i = 0; i < expr.length(); i++) {
            char c = expr.charAt(i);
            if (Character.isDigit(c)) {
                long value = 0;
                while (i < expr.length() && Character.isDigit(expr.charAt(i))) value = value * 10 + (expr.charAt(i++) - '0');
                i--;
                total += sign * value;
                sign = 1;
            } else if (c == '+') sign = 1;
            else if (c == '-') sign = -1;
            else if (c == '(') {
                savedTotal[depth] = total;
                savedSign[depth++] = sign;
                total = 0;
                sign = 1;
            } else if (c == ')') {
                depth--;
                total = savedTotal[depth] + savedSign[depth] * total;
            }
        }
        return total;
    }""",
 brute="""
    private String text;
    private int at;

    public long calculateWithParens(String expr) {
        StringBuilder tight = new StringBuilder();  // drop the spaces, then parse by recursive descent
        for (int i = 0; i < expr.length(); i++) if (expr.charAt(i) != ' ') tight.append(expr.charAt(i));
        text = tight.toString();
        at = 0;
        return sum();
    }

    /** A run of terms joined by + and -. */
    private long sum() {
        long value = term();
        while (at < text.length() && (text.charAt(at) == '+' || text.charAt(at) == '-')) {
            boolean plus = text.charAt(at++) == '+';
            long next = term();
            value = plus ? value + next : value - next;
        }
        return value;
    }

    /** A number, a bracket, or either of those negated. */
    private long term() {
        if (text.charAt(at) == '-') { at++; return -term(); }
        if (text.charAt(at) == '(') {
            at++;
            long inside = sum();
            at++;                                   // the matching ')'
            return inside;
        }
        long value = 0;
        while (at < text.length() && Character.isDigit(text.charAt(at))) value = value * 10 + (text.charAt(at++) - '0');
        return value;
    }""")


def main():
    os.makedirs(ROOT, exist_ok=True)
    for i, p in enumerate(P, 1):
        d = os.path.join(ROOT, f"{i:02d}-{p['slug']}")
        os.makedirs(d, exist_ok=True)
        meta = {"slug": p["slug"], "topic": "stack", "stage": p["stage"], "order": i, "title": p["title"],
                "difficulty": p["difficulty"], "whatsNew": p["whats"]}
        if p.get("d"):
            meta["design"] = p["d"]
        else:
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
                                                     else "class Solution {" + body + "\n}\n"))
        tests = {"examples": [{"input": a, "output": o, **({"explanation": e} if e else {})} for a, o, e in p["examples"]],
                 "tests": [{"input": t} for t in p["tests"]],
                 "generated": p["gen"], "crosscheck": p["cross"]}
        with open(os.path.join(d, "tests.json"), "w", encoding="utf-8") as f:
            json.dump(tests, f, ensure_ascii=False, separators=(",", ":"))
    print(len(P), "problems written")

if __name__ == "__main__":
    main()
