# import array
# numbers = array.array('i',[1,2,3,4,5])
# print(numbers)

#create array
# import array
# floats=array.array('f',[1.1,2.2,3.3])
# print(floats)

#operation
#1 accessing elements
# import array
# nums = array.array('i',[10,20,30,40,50])
# print(nums[0])
# print(nums[2])

# #2 slicing
# import array
# nums = array.array('i',[10,20,30,40,50])
# print(nums[1:4])
# print(nums[::-1])

# #adding
# import array
# nums = array.array('i',[1,2,3])
# nums.append(4)
# print(nums)

# #3 removing
# import array
# nums = array.array('i',[1,10,2,3])
# del nums[1]
# print(nums)

import array
nums = array.array('i',[1,10,2,3,5])
print(min(nums))
#
import array
nums = array.array('i',[1,10,2,3,5])
print(max(nums))
#
import array
nums = array.array('i',[1,10,2,3,5])
print(sum(nums))
#
import array
nums = array.array('i',[1,10,2,3,5])
print(len(nums))
