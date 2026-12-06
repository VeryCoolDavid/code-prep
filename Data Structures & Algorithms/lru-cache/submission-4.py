class Node:
    def __init__(self, key , val):
        self.key,self.val = key, val
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        ## left = least recently used, right = most recently used
        self.left, self.right = Node(0,0), Node(0,0) ## initialization with dummy node
        self.left.next, self.right.prev = self.right, self.left ## connecting the left and right
    
    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])        
        
        if self.capacity < len(self.cache): ## if the capacity exceeds remove the left
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
    def remove (self, node: Node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def insert (self, node:Node): ##insert at the right and update the list
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.prev, node.next = prev, nxt
