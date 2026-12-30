# Writing a problem book

A problem lives in `problems/<topic>/<NN>-<slug>/`:

| File | Contents |
|---|---|
| `problem.json` | slug, title, stage (0-based index into the topic's stages in `topics.json`), order, difficulty, `whatsNew` (the one idea this rung adds), `function` (method signature) or `design` (a class), `timeLimitMs`, `hints` (questions, mildest first), `trigger` ("when I see X → think Y"), optional `compare`, `outputArg`, `cycle` |
| `statement.md` | The statement and constraints (Markdown). Write your own; don't copy LeetCode text. |
| `Solution.java` | Reference solution (`class Solution`). Never sent to users. |
| `Brute.java` | Independent slow solution, used only by `crosscheck`. |
| `tests.json` | `examples` (shown, with expected output and optional explanation), `tests` (hidden; output optional), `generated` (specs for big hidden tests), `crosscheck` (specs for small random inputs) |

Supported parameter/return types: `int long double boolean char String`, their arrays, `int[][] long[][] char[][] String[][]`,
`List<Integer> List<Long> List<String> List<List<Integer>> List<List<String>>`, `ListNode`, `ListNode[]`,
`TreeNode` (level-order arrays with `null`).
For in-place problems use `"returns": "void", "outputArg": <index>`.

### Design (class) problems

Replace `function` with `design` when the user implements a whole class:

```json
"design": {
  "className": "MinStack",
  "constructor": [],
  "methods": [
    {"name": "push", "returns": "void", "params": [{"name": "x", "type": "int"}]},
    {"name": "getMin", "returns": "int", "params": []}
  ]
}
```

Each test takes one argument, `calls`: a list of `[name, [args…]]` pairs whose first entry is the constructor, e.g.
`[["MinStack",[]],["push",[5]],["getMin",[]]]`. The expected output has one entry per call — `null` for the
constructor and for `void` methods, otherwise the return value — so `Solution.java` computes it exactly as for a
function problem. `EXACT` compares element-wise, and so does `FLOAT`.

Big call lists come from the `ops` generator:

```json
{"kind": "ops", "count": 100000, "ctor": "MinStack", "ctorArgs": [],
 "methods": [{"name": "push", "weight": 5, "args": [{"kind": "int", "min": -1000, "max": 1000}], "sizeDelta": 1},
             {"name": "pop", "weight": 2, "needsSize": 1, "sizeDelta": -1},
             {"name": "getMin", "weight": 3, "needsSize": 1}]}
```

It keeps a running size, emits a method only once the size reaches its `needsSize`, and applies `sizeDelta`
afterwards, so `pop` is never generated on an empty structure. Argument specs are the ordinary scalar kinds.

### Linked lists with a cycle

Add a top-level `cycle` block. The test input then carries one argument **more** than the method takes:

```json
"function": {"name": "hasCycle", "returns": "boolean", "params": [{"name": "head", "type": "ListNode"}]},
"cycle": {"listArg": 0, "posArg": 1}
```

The harness builds the list from `listArg`, links its tail to the node at index `pos` (`-1` leaves it straight)
and calls the method without `pos`. Such a list is never serialised back, so these problems must return a
primitive. The API advertises `pos` as an extra input with a note explaining what the judge does with it.

Generator kinds (`TestGen`): `int`, `const`, `intArray`, `choiceArray`, `bits`, `intMatrix`, `gridWithEqualLines`,
`string`, `wordArray`, `nearPalindrome`, `sortedWithBuffer`, `disjointIntervals`, `ranges` (of an array/string argument),
`rects` (of a matrix argument), `updates`, `intervals`, `trips`, `sentence`, and `shuffleOf` / `sentenceFor` /
`subsequenceOf` / `insertBackspacePairs` (all of an earlier string argument). Sizes are `"n"` or `"nMin"`/`"nMax"`.
`rotatedSorted`, `pairsWithSingle`, `mountain`, `sortedMatrix` (row-major sorted), `sortedGrid` (each row and column
sorted; `"descending": true` to flip it) and `sortedPairs` (`[lo, hi]` value ranges) cover the binary-search shapes.
`ranges`/`rects`/`updates` accept `"wide": true` for near-full ranges, which is what makes naive per-query loops time out.
`intArray` accepts `"maxIsN": true` (with an optional `"maxOffset"`) for the "values are 1..n" problems, plus
`"sorted": true`, `"distinct": true` and `"descending": true` (which flips a sorted array, for searches that run
the other way round); `string` also accepts `"sorted": true` and `"distinctNeighbours": true`
(never the same character twice in a row — the worst case for a scan that stops early once it meets two
neighbouring equals, which nothing else can produce).
`permutationWithRepeat` (needs `n >= 2`) shuffles 1..n and overwrites one entry with a copy of another, so exactly one
value appears twice and exactly one is missing — `intArray` with `"maxIsN"` draws freely from 1..n and cannot promise
that shape. `sentence` (`"minWord"`, `"maxWord"`, `"alphabet"`, `"separator"`) joins words with a single separator
(default `" "`) into **one** string of length `n`, with none at either end: `sentenceFor` needs an earlier pattern
argument to copy, so it cannot be the only argument a method takes, which is what the "reverse the words in place"
shape needs. `"separator": "."` over a digit alphabet gives a well-formed dotted version string, every part non-empty.
`binaryTree` (`"shape"`: `random`, `skewed` or `complete`, with `"skewed": "left"`/`"right"` to force a chain's
direction, `"maxDepth"` to cap a random shape and `"distinct": true`), `bst` (distinct values inserted into a search
tree, `"shape"`: `random` or `skewed`) and `treeTraversal` (`"order"`: `preorder`, `inorder` or `postorder` of a tree
built from its own `"treeSeed"`, so two arguments can describe the same tree) all emit **compact** level-order arrays,
the format `toTreeNode` reads: children of a null are not listed and trailing nulls are trimmed, so a skewed tree of
10^5 nodes is ~2 * 10^5 entries. `treeValue` (`"of"`: a tree argument's index, `"exists"`: the probability the value is
in that tree, plus `"min"`/`"max"` to draw a missing one from) picks a node value to pass as `p`, `q` or a target.
`meetings` (`"q"`, `"maxGap"`, `"minLen"`, `"maxLen"`) gives `[start, end]` pairs whose starts strictly increase — so
they are all distinct — and whose lengths may reach past the next start, for the "book a room" scheduling problems.
`rowRanges` (`"of"` a grid argument, `"q"`, `"wide"`) gives `[row, c1, c2]` — one segment of one row — and
`rectUpdates` (`"rows"`, `"cols"`, `"q"`, `"min"`, `"max"`, `"wide"`) gives `[r1, c1, r2, c2, v]` over a grid stated by
size rather than by argument, which is what a 2D difference array needs. `rects` measures a row with `lengthOf`, so it
also works on a `char[][]` grid built from `wordArray`.

## Rules of thumb for a good ladder

* Each rung changes **one** thing from the previous rung, and `whatsNew` says what.
* Start embarrassingly easy. The first two or three rungs build the mechanics; intuition comes from the middle rungs.
* Hints are questions that point at the bottleneck, not the answer.
* Big generated tests must make the brute force time out: check with
  `java -cp build/cli dev.dsaladder.cli.JudgeCli judge problems <slug> submit < problems/.../Brute.java`.

## Verify

```bash
mkdir -p build/cli
javac -d build/cli $(find src/main/java/dev/dsaladder/{judge,problems,cli} -name '*.java')
cp -r src/main/resources/judge build/cli/
java -cp build/cli dev.dsaladder.cli.JudgeCli check problems
java -cp build/cli dev.dsaladder.cli.JudgeCli crosscheck problems
```
