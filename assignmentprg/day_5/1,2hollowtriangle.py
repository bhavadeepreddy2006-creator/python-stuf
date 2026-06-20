# sample output:
#  * * * * * 
#   *     * 
#    *   * 
#     * * 
#      * 

# Enter the value:5
#    * * * * * 
#       * * * 
#      *   * 
#       * * 
#        * 

# Enter the value:15
#    * * * * * * * * * * * * * * * 
#       * * * * * * * * * * * * * 
#      *   * * * * * * * * * * * 
#       * *   * * * * * * * * * 
#        * * *   * * * * * * * 
#         * * * *   * * * * * 
#          * * * * *   * * * 
#           * * * * * *   * 
#            * * * * * * * 
#             * * * * * * 
#              * * * * * 
#               * * * * 
#                * * * 
#                 * * 
#                  * 

#upper half
# completed
k= int(input("Enter the value:"))
for i in range(k+1):
    for s in range(i):
        print(" ",end="")
    for j in range(k-i+1):
        if j==0 or j==k-i or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

# sample output:
#      * 
#     * * 
#    *   * 
#   *     * 
#  *       *
# * * * * * *

#lower half
# completed
# k= int(input("Enter the value:"))
for i in range(k):
    for s in range(k-i):
        print(" ",end="")
    for j in range(i+1):
        if j==0 or j==i or i==k-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
