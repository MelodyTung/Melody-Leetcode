#
# @lc app=leetcode.cn id=380 lang=python3
#
# [380] O(1) 时间插入、删除和获取随机元素
#

# @lc code=start
import random


class RandomizedSet:
    def __init__(self):
        self.vals: list[int] = []
        self.index: dict[int, int] = {}  # val : index

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False
        self.index[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val: int) -> bool:
        if not val in self.index:
            return False
        i = self.index[val]
        last_val =self.vals[-1]
        self.vals[i] = last_val
        self.index[last_val] = i
        self.vals.pop()        
        del self.index[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
# @lc code=end
