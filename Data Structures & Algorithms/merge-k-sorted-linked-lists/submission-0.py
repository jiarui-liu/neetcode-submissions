# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKListsHelper(self, lists, start, end):
        if end <= start:
            return None
        if end - start == 1:
            return lists[start]
        
        return self.merge(self.mergeKListsHelper(lists, start, (start+end)//2), self.mergeKListsHelper(lists, (start+end)//2, end))

    def merge(self, list1, list2):
        # # [1, 6, 8]
        # # [2, 5, 9]
        # new_list = []
        # i1, i2 = 0, 0
        # while i1 < len(list1) and i2 < len(list2):
        #     if list1[i1] < list2[i2]:
        #         new_list.append(list1[i1])
        #         i1 += 1
        #     else:
        #         new_list.append(list2[i2])
        #         i2 += 1

        # if i1 < len(list1):
        #     for i in range(i1, len(list1)):
        #         new_list.append(list1[i1])
        # else:
        #     for i in range(i2, len(list2)):
        #         new_list.append(list2[i2])
        # return new_list

        new_list = ListNode()
        curr_list = new_list

        while list1 and list2:
            if list1.val < list2.val:
                curr_list.next = list1
                list1 = list1.next
                curr_list = curr_list.next
            else:
                curr_list.next = list2
                list2 = list2.next
                curr_list = curr_list.next
        
        if list1:
            curr_list.next = list1
        else:
            curr_list.next = list2


        return new_list.next

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        return self.mergeKListsHelper(lists, 0, len(lists))
        # [start, end)
        # [start, (start+end)//2+1)
        # [(start+end)//2+1, end)