import java.util.*;

class LRUCache {

    /** A node of the recency chain, which is doubly linked so that any node can be unhooked at once. */
    private static final class Node {
        final int key;
        int value;
        Node prev, next;

        Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private final int capacity;
    private final Map<Integer, Node> byKey = new HashMap<>();
    private final Node front = new Node(0, 0), back = new Node(0, 0);   // guards: front.next is the newest

    public LRUCache(int capacity) {
        this.capacity = capacity;
        front.next = back;
        back.prev = front;
    }

    public int get(int key) {
        Node node = byKey.get(key);
        if (node == null) return -1;
        unhook(node);
        pushFront(node);
        return node.value;
    }

    public void put(int key, int value) {
        Node node = byKey.get(key);
        if (node != null) {
            node.value = value;
            unhook(node);
            pushFront(node);
            return;
        }
        if (byKey.size() == capacity) {
            Node oldest = back.prev;                // the node nobody has touched for the longest
            unhook(oldest);
            byKey.remove(oldest.key);
        }
        node = new Node(key, value);
        byKey.put(key, node);
        pushFront(node);
    }

    private void unhook(Node node) {
        node.prev.next = node.next;
        node.next.prev = node.prev;
    }

    private void pushFront(Node node) {
        node.next = front.next;
        node.prev = front;
        front.next.prev = node;
        front.next = node;
    }
}
