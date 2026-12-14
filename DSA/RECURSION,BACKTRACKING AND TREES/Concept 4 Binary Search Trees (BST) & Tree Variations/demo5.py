# Problem #5: LeetCode 208 - Implement Trie (Prefix Tree)

class TrieNode:
    def __init__(self):
        # Har letter ke liye agla node store karega: {'a': TrieNode(), ...}
        self.children = {}
        # True tab hoga jab jahan koi poora word khatam ho isko end ch per true ajata ha baki pe false hi rehta ha
        self.is_end = False

class Trie:#class ke without init constructor nahi banta or init mrin hm vo cheeze dalte jo br br neche hr functions
    # mein ani so hame repeat nahi karna parta
    def __init__(self):
        # Khali Root node se shuru karte hain
        self.root = TrieNode()

    # 1. Word ko Trie mein insert karna
    def insert(self, word):
        curr = self.root
        for ch in word:
            # Agar is letter ka rasta nahi bana toh naya TrieNode banao
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            # Agle letter ke node par kadam rakho
            curr = curr.children[ch]
        # Word ke aakhri letter par Green Flag (is_end = True) laga do
        curr.is_end = True

    # 2. Check karna ke poora word mojud hai ya nahi
    def search(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        # Sirf rasta milna kaafi nahi—aakhri node par is_end True hona zaroori hai!
        return curr.is_end

    # 3. Check karna ke kisi word ka prefix (shuruat) mojud hai ya nahi
    def starts_with(self, prefix):
        curr = self.root
        for ch in prefix:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        # Poora prefix rasta mil gaya toh True!
        return True

# --- Test Cases ---
trie = Trie()
trie.insert("apple")

print("Search 'apple':", trie.search("apple"))           # Output: True (poora word hai)
print("Search 'app':", trie.search("app"))               # Output: False (abhi sirf prefix hai, is_end False)
print("StartsWith 'app':", trie.starts_with("app"))      # Output: True (prefix mojud hai!)

trie.insert("app")                                       # Ab "app" ko as a full word insert kiya
print("Search 'app' after insert:", trie.search("app"))  # Output: True!