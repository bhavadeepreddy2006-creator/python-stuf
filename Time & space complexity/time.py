'''
Anology:

you are given with 2 progras where it is generation the same output

how will you deside which one to use?
1. Faster program
2. less memory
3. efficiency

Algorithamic comlexity == efficiency

two types:
1.TIme complexity
2. space complexity

example:
1. Time comlexity: Faster result in google
2. space complexity:
                Mark-zukerberg --> css(20kb)
                    /       \
                A=19kb     B=18kb
                10LPA       30LPA
        Dialy active users of meta ==> 200cr
        by heiring B meta can save 70 Lakhs in year even if B is payed with extra 20 Lakhs then also 50 Lakhs will be remained


Time complexity ?
Time complexity mesures hoe the running time grows as the size of input

3- Techniques to measure time comlexity

Type 1: Stop watch methond
'''

# import time
# start=time.time()
# for i in range (1,1001):
#     print(i)
# print(time.time()-start)
'''
problems in above technique
1.different system diff time
2.different compilers/diff interpreers
3.background app effective
4. Internet/cpu/GPU/ affect the performance


Type 2: Counting the num of operations
Not measures the time in seconds but counts operations
'''
# Example:
# def c_to_f(c):
#     return c*9/5+32

# No of opearations in the function
# mul=1
# div=1
# add=1
# Total no.of operations=3

# def mysum(x):
#     total=0 #no.of op 1
#     for i in range(x+1):#no.of op 1
#         total+=1#no.of op 2
#     return total

# 1+2x (x=input)

'''
Type 3: Order of growth

Notation:

Asymptotic Notations

1. Big Oh o(): Calcuate the upper bound {worst time complexity}
2. Omega Notation : Best case complexity
3. Theta Notation : Avg case comlpexity

Example: Linear search

arr=[1,2,3,4,5,6,7,8]

arr[0]== Targate #best case
arr[4]== targate #avg case
arr[last]== targate #worst case comlexity

Big Oh: worst time  growth

Focus:
1.Measureing the saclabitlity
2.Machine Independent
3.Focuses on growth
4.Ignores the hardware


calculation of time complexity in Big Oh Notation

Big Oh (Rules)
1.additive constants(remove)
        1+2n -->2n
2.Multiplicative constants(remove)
        2n --->n

        time complexity -->0(n)

a=10
b=20
c=a+b

for i in range(1,101):

O(n) #order of n

Nested loops:

for i in range(1,n+1):
    for j in range(i):
        print(i)
O(n^2)#order of n^2

Equation: n^2+n+10 --> after removing additive constents n^2+n ---> O(n^2) ---> Nested loops in the program

for i in range(1,100):
    print(i)
for j in range(1,50):
    print(j)

for first i loop n
for second j loop n
n+n=2n

o(2n)

#practiece

1. n^2+10000n+3^1000

O(n^2)

2.log(n)+n+4

O(n)

3. 0.0001*n*log(n)+300n

O(nlog(n))

4. 2n^30+3^n

O(3^n)

#Complexity classes

1.Constant Time -->O(1)
--->time take will be always same

arr=[10,20,30]
arr[i]
-->If the input increases time stays constant

2.Linear Time complexity -->O(n)

for i in arr:
    print(i)

Growes along with input

3. Quadratic time ---->O(n^2)

Nested loops
for i in range(1,n+1):
    for j in range(i):
        print(i)

outer loop runs n times and inner loop runs with outerloops 

4.logarithmic Time -->O(log(n))

large input:smaller growth
very efficient

Best Example:
1.Binary Search

arr=[1,6,8,3,5,7,10]
arr=[1,3,5,6,7,8,10]

index/2

5. Linearithamic ---->O(n log(n))

Better than quadratic and used in industry

6.Exponential: ---->O(2^n)

Very slow, not much used

Example: recursive fibonacii

Dangerous for large input

while n>1:
    n=n//2

loop dividing with 2 --->O(log(n))

'''