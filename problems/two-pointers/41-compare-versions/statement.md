A package manager compares version strings such as `"1.02.3"`. The parts between the dots are compared as numbers, so leading zeros make no difference, and a version with fewer parts is read as if the missing parts were `0`.

Return `-1` if `a` comes before `b`, `1` if `a` comes after `b`, and `0` if they describe the same version.

**Constraints**
- `1 <= a.length <= 500`
- `1 <= b.length <= 500`
- `a and b consist of digits and '.'`
- `every part holds between 1 and 9 digits, and neither string starts or ends with '.'`
