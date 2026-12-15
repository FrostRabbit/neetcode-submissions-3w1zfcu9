class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2): nums1, nums2 = nums2, nums1
        n1 = len(nums1)
        n2 = len(nums2)
        t =  n1 + n2
        l = 0
        r = n1
        half = t//2
        even = (t % 2 == 0)
        while l<=r:
            mid = (l+r)//2
            remain = half - mid

            left_1 = nums1[mid-1] if mid > 0 else float('-inf')
            right_1 = nums1[mid] if mid < n1 else float('inf')
            left_2 = nums2[remain-1] if remain > 0 else float('-inf')
            right_2 = nums2[remain] if remain < n2 else float('inf')

            if left_1 <= right_2 and right_1 >= left_2:
                m = right_1 if right_1 < right_2 else right_2
                if even:
                    return ((left_1 if left_1 > left_2 else left_2)+m)/2
                else:
                    return m
            
            if left_1 > right_2:
                r = mid-1
            else:
                l = mid+1 
            
