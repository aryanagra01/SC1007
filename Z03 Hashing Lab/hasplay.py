def hash_search(slef, key):
    index = self._has(key)
    current = self.table[index]
    while current:
        if current.key == key:
            reurn True
        current= current .next
    ereturn False

ddef hash_insert(self, key):
    index = self._has(key)
    current = self.table[index]
    

    def hash_insert(self, key, value=1):
        index = self.hash(key)
        current = self.table[index]

        while current is not None:
            if current.data == key:
                current.value += value
                return
            current = current.next
        
        new_node = Node(key, value)
        new_nod
        self.table[index] = new_node

    def delete:
        index
        previous = None
        curreny

        while curreny
            if curren.key == key
                is preivou is none:
                    #head 
                    talee = current.next
                else:
                    preivous.next = cuurent.next
                return
            prevos

        return Flase

        def printf
            for index, head in enumerate(self.table):
                print 

    
    def hash_search(self, key):
        
        for i in range(self.size):
            index = self.hash(key + i)
            node = self.table[index]
            if node is None:
                return -1
            if not node.deleted and node.key == key:
                return index

        return -1

    def hash_insert:
        first_deleted = None

        for i in range(self.size):
            index = self.hash(key + i)
            node = self.table[index]

            3 things to checks
            1. if there is none

            if node is None:
                if not first_deleted:
                    choice = index
                else:
                    choice = first_deleted
                
                self.table[choice] = Node(key)
                self.count += 1
                return True

            2. if delted sae it

            if node.deleted:
                if not first_deleted:
                    first_deleted = index

            3. all gone thru but there sitll be deleted one 
        if first_deleted:
            self.table[first_deleted] = Node(key)


        def has_delete:
            index




        def insert(self, key):
            first_deleted = None

            for i in range(self.size):
                
                index = self.hash(key+i)
                node = self.table[index]

                #4 check, none(with wnad with deletd), then if deleted, save first
                #3. elif check if same key after , thenall gone hru

                if node is None:
                    if first_deleted:
                        choice  = first_deleted
                    else:
                        choice = index
                    self.table[choice]  = node(key)
                    self.size += 1
                    return True
                
                if node.deletd:
                    if not first_deleted:
                        first_deleted = index
                elif node.key == key:
                    return False

            if first_deleted:
                self.table[first_deleted]  = node(key)
                self.size += 1
                return True
            return False
                

        def longest_consecutive(nums):
            ht = HashTable(len(nums))

            for num in nums:
                if not ht.hash_search(num):
                    ht.hash_insert(num)
                
            longest = 0

            for num in nums:
                if ht.hash_search[num - 1]:
                    continue
                
                current = num
                while ht.hash_search[current + 1]:
                    current += 1
                    longest += 1
                
                if 
