class RandomizedSet(object):

    def __init__(self):
        self.arr=[]
        
    def insert(self, val):
        if val in self.arr:
            return False
        self.arr.append(val)
        return True
        
    def remove(self, val):
        if val not in self.arr:
            return False
        self.arr.remove(val)
        return True
        

    def getRandom(self):
        return random.choice(self.arr)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()