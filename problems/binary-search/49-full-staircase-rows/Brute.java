import java.util.*;

class Solution {
    public long fullRows(long coins) {
        long rows = (long) Math.sqrt(2.0 * coins);              // a double gets close, then it is corrected
        while (rows > 0 && rows * (rows + 1) / 2 > coins) rows--;
        while ((rows + 1) * (rows + 2) / 2 <= coins) rows++;
        return rows;
    }
}
