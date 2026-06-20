
# kandane's algorithm:max sub arrays problems
# a= [2,-1,3,-2,4]
# find the contigious sud array with max sum
# subarry: [-1,3,-2] right
#          [2,3] invalid

# subarrays     sum
# [2]           2
# [2,-1]        1
# [2,-1,3]      4
# [2,-1,3,-2]   2
# [2,-1,3,-2,4] 6

# i=1
# [-1]        1
# [-1,3]      2
# [-1,3,-2]   0

# '''
# '''
# kadane's algorithm main idea

# at every element we decide:

# two choices:
# 1.continue previous sub array
#          (or)
# 2.start a new subarray

# current_sum = -5
# next_element = 10

# -5+10 = 5  #discarding the pervious (-ve)
# next == 10
# arr = [2,-1,3,-2,4]

# current_sum = 2
# max_sum = 2

# index:1
#     -1
#     choice1:extend the array
#     2+(-1)=1

#     choice2:stat anew array
#     -1
#  current_sum=4
#  max_sum = max(2,4)=4   
# index3:-2
# choice1: extend the arry
#      2+(-1)=1+3=4+(-2)=2
#      choice2:start a new array
#      -2
# current_sum = max(4,2)=4
# max_sum = max(4,4)=4

# index4:4
# choice:extend the array
#   2+(-1)=1+3=4-2=2+4=6
#   choice2:start a new array
#   4
# current_sum = 6
# max_sum=max(4,6)=6


# formulas
# current_sum=max(arr[i],current_sum+arr[i])
# max_sum = max(max_sum,current_sum)

# problem: maximmum winning streak
# a cricket player gains or loses points in each match

# positive ---> won points
# negative ---> lost points

# the coach wants to find the continuous winning streak with maximum performance

# but instead of returning the sum ,return the:
# maximum score
# starting index
# ending index

# example:

# input:
# scores = [-2,4,-1,5,-3,2]

# output:

# maximum score =8
# start index = 1
# end index = 3

# subarray:
# [4,-1,5]


'''
maximum winning streak

A cricket player gains or loss points in each match
positive -> won points
negative ->lost points
 the coach wants to find the longest continuous winning streak with maximum points
 but insted of running sum,
 return the
 
 maximum score
 starting index
 
 ending index
 example

 Input:
 scores = [-2,4,-1,5,-3,2]
 output:
    maximum score = 8
    starting index = 1
    ending index = 3
    subarray = [4,-1,5]
'''
arr = [-2,4,-1,5,-3,2]
current_sum = arr[0]
max_sum = arr[0]
starting_index = 0
ending_index = 0
for i in range(1, len(arr)):
    if current_sum + arr[i] > arr[i]:
        current_sum += arr[i]
    else:
        current_sum = arr[i]
        starting_index = i
    if current_sum > max_sum:
        max_sum = current_sum
        ending_index = i


print(max_sum)
print(starting_index)
print(ending_index)
print(arr[starting_index:ending_index+1])