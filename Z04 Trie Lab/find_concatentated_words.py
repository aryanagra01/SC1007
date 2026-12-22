# Q4: Concatenated Words (Trie)
# Given a dictionary of words, find all words that can be formed
# by joining 2 or more shorter words from the same dictionary.
# You may use a Trie to store and search the words.
#
# Example:
# Input: ["cat", "cats", "catsdogcats", "dog", "dogcatsdog",
#         "hippopotamuses", "rat", "ratcatdogcat"]
# Output: ["catsdogcats", "dogcatsdog", "ratcatdogcat"]
#
# Return all concatenated words in any order.

def find_concatenated_words(dictionary):
    trie = Trie()

    # Step 1: Insert all words into Trie
    for word in dictionary:
        if word:
            trie.insert(word)
            
    #word	The original word we're checking
    #start	The index where we begin checking the remaining characters
    #count	How many complete dictionary words we've already found
    def can_word(word, start, count)

        #check if we reach end of orignial word
        if start == len(word)
            #so that if like cat and the word is ca, it doesnt get sent back
            #This prevents a normal dictionary word from being incorrectly classified as concatenated.
            return count >= 2
        
        #we want to check the new word from the node again becaseu the tire sats from the roots
        node = trie.root

        #
        for i in range(start, len(word)):
            node = trie._find_child(node, word[i])

            if not node:
                return False

def find_concatenated_words(self, dictionary):

    # Step 1: Build Trie
    trie = Trie()
    for word in dictionary:
        if word:
            trie.insert(word)

    # Step 2: Recursively check if a word can be split
    def can_form(word, start, count):

        # Reached the end of the word
        # Valid only if we used at least 2 components
        if start == len(word):
            return count >= 2

        # Restart from Trie root for each new component
        node = trie.root

        #loop to keep going down the children
        for i in range(start, len(word)):

            node = trie._find_child(node, word[i])

            # Current substring is not a valid prefix
            if node is None:
                return False

            # Found a complete dictionary word
            if node.is_end_of_word:

                # Try forming the remaining letters
                #reusiveely call to check the remianing words if that can be concatated
                #increase count so that the base case can work
                #i+1 also 
                if can_form(word, i + 1, count + 1):
                    return True

        return False
    
    # Step 3: Check every word
    result = []

    for word in dictionary:
        if can_form(word, 0, 0):
            result.append(word)

    return result


    # Q4: Concatenated Words (Trie)
# Given a dictionary of words, find all words that can be formed
# by joining 2 or more shorter words from the same dictionary.
# You may use a Trie to store and search the words.
#
# Example:
# Input: ["cat", "cats", "catsdogcats", "dog", "dogcatsdog",
#         "hippopotamuses", "rat", "ratcatdogcat"]
# Output: ["catsdogcats", "dogcatsdog", "ratcatdogcat"]
#
# Return all concatenated words in any order.

def find_concatenated_words(dictionary):
    trie = Trie()
    for word in dictionary:
        trie.insert(word)

    def can_word(word, start, count):
        if start = len(word):
            return count >= 2
        
        node = trie.root

        for i in range(i, len(word)):
            child = node.find_child(word[i])

            if child is None:
                return False
            
            if child.is_end_of_word:
                if can_form(word, i + 1, count + 1):
                    return True
        
        return False
    
    result = []

    for word in dictionary:
        if can_word(word, 0, 0):
            result.append