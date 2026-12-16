import java.util.*;

class Solution {
    public long brightestPosition(int[][] lamps) {
        // one primitive per event: the position doubled, with the low bit set when the light stops here.
        // Packing it this way means Arrays.sort can sort longs directly instead of comparing pairs.
        long[] events = new long[2 * lamps.length];
        int at = 0;
        for (int[] lamp : lamps) {
            events[at++] = ((long) lamp[0] - lamp[1]) * 2;
            events[at++] = (((long) lamp[0] + lamp[1] + 1) * 2) | 1;
        }
        Arrays.sort(events);
        long lit = 0, best = 0, where = events[0] >> 1;
        for (int i = 0; i < events.length; ) {
            long position = events[i] >> 1;
            while (i < events.length && events[i] >> 1 == position)
                lit += (events[i++] & 1) == 0 ? 1 : -1;
            if (lit > best) {                                // strictly greater, so a tie keeps the earlier spot
                best = lit;
                where = position;
            }
        }
        return where;
    }
}
