import java.util.*;

class LRUCache {
    private final int capacity;
    private final List<int[]> entries = new ArrayList<>();      // oldest use first, searched from scratch every call

    public LRUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int at = indexOf(key);
        if (at < 0) return -1;
        int[] entry = entries.remove(at);
        entries.add(entry);
        return entry[1];
    }

    public void put(int key, int value) {
        int at = indexOf(key);
        if (at >= 0) entries.remove(at);
        else if (entries.size() == capacity) entries.remove(0);
        entries.add(new int[]{key, value});
    }

    private int indexOf(int key) {
        for (int i = 0; i < entries.size(); i++) if (entries.get(i)[0] == key) return i;
        return -1;
    }
}
