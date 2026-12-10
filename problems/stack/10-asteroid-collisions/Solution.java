import java.util.*;

class Solution {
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
    }
}
