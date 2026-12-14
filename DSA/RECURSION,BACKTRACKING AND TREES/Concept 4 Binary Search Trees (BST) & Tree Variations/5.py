# Problem #5: LeetCode 208 - Implement Trie (Prefix Tree)
class TrieNode:
    def __init__(self):
        self.children={}

        self.is_end=False

class Trie: #class ke without init constructor nahi banta or init mrin hm vo cheeze dalte jo br br neche hr functions
    # mein ani so hame repeat nahi karna parta
    def __init__(self):
        self.root=TrieNode()

    def insert (self,word):
        curr=self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch]=TrieNode()
            curr=curr.children[ch]

        curr.is_end=True


    def search (self,word):
        curr=self.root
        for ch in word :
            if ch not in curr.children:
                return False
            curr=curr.children[ch]

        return curr.is_end

    def starts_with (self,prefix):
        curr=self.root
        for ch in prefix:
            if ch not in curr.children:
                return False
            curr=curr.children[ch]

        return True 
       
trie = Trie()
trie.insert("apple")

print("Search 'apple':", trie.search("apple"))           # Output: True (poora word hai)
print("Search 'app':", trie.search("app"))               # Output: False (abhi sirf prefix hai, is_end False)
print("StartsWith 'app':", trie.starts_with("app"))      # Output: True (prefix mojud hai!)

trie.insert("app")                                       # Ab "app" ko as a full word insert kiya
print("Search 'app' after insert:", trie.search("app"))  # Output: True!



