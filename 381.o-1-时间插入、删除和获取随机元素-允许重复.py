#
# @lc app=leetcode.cn id=381 lang=python3
#
# [381] O(1) 时间插入、删除和获取随机元素 - 允许重复
#

# @lc code=start
class RandomizedCollection:

    def __init__(self):
        self.vals = []
        self.index = {}
        

    def insert(self, val: int) -> bool:
        self.vals.append(val)
        pos = len(self.vals) - 1
        self.index.setdefault(va)
        

    def remove(self, val: int) -> bool:
        

    def getRandom(self) -> int:
        


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
# @lc code=end

