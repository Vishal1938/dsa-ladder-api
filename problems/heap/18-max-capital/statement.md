A fund starts with `w` of capital and may finance at most `k` projects, one after another. A project can only be financed if the fund's capital is at least that project's requirement, and finishing it adds its profit to the capital. Each project can be financed at most once.

Return the largest capital the fund can end up with.

**Constraints**
- `1 <= k <= 10^5`
- `0 <= w <= 10^9`
- `1 <= profits.length == capital.length <= 10^5`
- `0 <= profits[i] <= 10^4`
- `0 <= capital[i] <= 10^9`
- `the final capital can exceed what an int holds`
