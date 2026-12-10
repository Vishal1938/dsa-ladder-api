A file browser shows the address of the current folder, and the user has typed one by hand with stray slashes and dot segments in it.

Tidy `path` up and return it. A single `.` means "stay here", `..` means "go to the parent" (and does nothing at the top), repeated slashes count as one, and the result starts with a single `/` and has no trailing slash unless it is the root `/` itself.

**Constraints**
- `1 <= path.length <= 2 * 10^5`
- `path starts with /`
- `path consists of English letters, digits, '.', '_' and '/'`
