'''
Problem Statement: You are given two sorted arrays. Merge them into a single sorted
array using the Two Pointers technique.
Input Format:
First line: N (size of first array)
Second line: N sorted integers
Third line: M (size of second array)
Fourth line: M sorted integers
Output Format: Print the merged sorted array.
Sample Input:
4
1 3 5 7
5
2 4 6 8 9
Sample Output:
1 2 3 4 5 6 7 8 9
'''
n = int(input())
arr1 = list(map(int, input().split()))
m = int(input())
arr2 = list(map(int, input().split()))
i, j = 0, 0
merged = []
while i < n and j < m:
    if arr1[i] < arr2[j]:
        merged.append(arr1[i])
        i += 1
    else:
        merged.append(arr2[j])
        j += 1
print(*merged)