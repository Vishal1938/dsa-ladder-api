import java.util.*;

class Solution {
    public int minLengthAfterTrims(String s) {
        StringBuilder tape = new StringBuilder(s);                   // actually cut the tape up, step by step
        while (tape.length() > 1 && tape.charAt(0) == tape.charAt(tape.length() - 1)) {
            char c = tape.charAt(0);
            while (tape.length() > 0 && tape.charAt(0) == c) tape.deleteCharAt(0);
            while (tape.length() > 0 && tape.charAt(tape.length() - 1) == c)
                tape.deleteCharAt(tape.length() - 1);
        }
        return tape.length();
    }
}
