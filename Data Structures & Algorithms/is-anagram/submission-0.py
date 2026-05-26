class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1 = list(s)
        list2 = list(t)
        list1_sort = sorted(list1)  
        list2_sort = sorted(list2)
        if (len(list1)!= len(list2)):
            return False
        if (list1_sort == list2_sort):
             return True
        else:
            return False


        