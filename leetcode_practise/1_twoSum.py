class Solution(object):
    def twoSum(self, nums, target):
        hashmap = {}

        for i in range(len(nums)):
            emp = target - nums[i]

            if emp in hashmap:
                return [hashmap[emp],i]

            hashmap[nums[i]] = i

#Ở đây sử dụng haspmap. Key-value để làm.
#Đầu tiên khởi tạo 1 hashmap rỗng để lưu những giá trị cần lưu sau này
# đầu tiên ta sẽ duyệt qua mảng theo độ dài của mảng
# sau đó ta sẽ tính giá trị need cần tìm, nếu need đó xuất hiện trong hashmap
# return giá trị của trùng với key hashmap[emp] và i
# nếu không có -> thêm cặp mới trong hashmap bằng cặp giá trị vừa duyệt. 

