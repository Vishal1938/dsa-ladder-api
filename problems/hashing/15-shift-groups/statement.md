Shifting a word moves every one of its letters forward by the same number of places in the alphabet, with `z` wrapping round to `a` — so `"az"` shifted by one becomes `"ba"`. Two words belong together when one can be shifted into the other.

Return the groups. Each word belongs to exactly one group. List the **groups in the order their first word appears** in the input, and the **words inside each group in input order**.

**Constraints**
- `1 <= words.length <= 2 * 10^4`
- `1 <= words[i].length <= 20`
- `words[i] consists of lowercase English letters`
