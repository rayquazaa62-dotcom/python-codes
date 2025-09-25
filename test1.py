#1
import array
nums = array.array('i',[1,2,3,4,])
print(nums[0])
print(nums[-1])

#2
import array
nums = array.array('i',[1,2,3,4,5,6])
slice_nums = nums[2:5]
print(slice_nums)
#3
import array
nums = array.array('i',[1,2,3,4,5,6])
slice_nums=nums[-2:-5]
print(slice_nums)
#4
import array
nums = array.array('i',[5,10,15,20,25,30])
slice_nums=nums[1::2]
print(slice_nums)

#5
import array
nums = array.array('i',[5,10,15,20,25,30])
slice_nums=nums[:4]
total =0
for num in slice_nums:
    total +=num
print(slice_nums)
print(total)

#6
import array
nums = array.array('i',[1,2,3,4,5,6])
reversed_nums = nums[::-1]
print(reversed_nums)