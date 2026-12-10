A comment field mixes letters with round brackets, and the renderer rejects it unless the brackets balance. Letters must all be kept.

Delete as few brackets as possible so that the rest is balanced, and return the result. To make the answer unique: delete a closing bracket at the moment it turns out to have no opener waiting, and at the end delete every opener that is still unmatched.

**Constraints**
- `1 <= s.length <= 10^5`
- `s consists of lowercase English letters and the characters ( and )`
