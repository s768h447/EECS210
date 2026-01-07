#!/usr/bin/env python
# coding: utf-8

# In[43]:


#   02/07/23
#   Samuel Harrison 3042384
#   EECS 210 Assignment 3
#   this assignment tests relationships between variables for EECS 210 in Python
def main():
    #   defines tuple of lists for further usage
    R1 = {(1, 1), (2, 2), (3, 3)}
    R2 = {(1, 1), (1, 2), (1, 3), (1, 4)}

    #   R1 union R2
    #   finds all unique lists in R1 and R2
    print('1a')
    print(R1.union(R2), '\n')

    #   R1 intersection R2
    #   finds all non-shared lists in R1 and R2
    print('1b')
    print(R1.intersection(R2), '\n')

    #   R1 difference R2
    #   finds the difference between lists in R1 and R2
    print('1c')
    print(R1.difference(R2), '\n')

    #   R2 difference R1
    #   finds the difference between lists in R2 and R1
    print('1d')
    print(R2.difference(R1), '\n')

    #    takes in both tuples
    def composition(arr1, arr2):
        my_arr = []

        #    nested for loop that appends if x for one equals y for two, then takes x for two and y for one
        [my_arr.append((pair2[0], pair1[1])) if pair1[0] == pair2[1] else False for pair1 in arr1 for pair2 in arr2]

        print(my_arr, '\n')

    #    relation composition
    print('2')
        
    #    defines S and R for further usage
    R = {(1, 1), (1, 4), (2, 3), (3, 1), (3, 4)}
    S = {(1, 0), (2, 0), (3, 1), (3, 2), (4, 1)}    

    composition(R, S)
    
    #    relation compositition squared
    print('3')
    
    R = {(1, 1), (1, 4), (2, 3), (3, 1), (3, 4)}
    
    composition(R, R)
    
    #   R = {(x, y) | x + y = 0} on the set {-10, ..., -1, 0, 1, ..., 10}
    #   ordered pairs
    print('4a')

    ordered_pairs = []

    #   nested for loop with x and y values
    for x in range(-11, 11):

        for y in range(-11, 11):

            #   if x + y = 0, appends to list
            if x + y == 0:

                ordered_pairs.append([x, y])

    #   prints appended list
    print(ordered_pairs)

    #   reflexive property
    print('\n4b')

    my_list = []

    #   nested for loop with x and y values
    for x in range(-11, 11):

        for y in range(-11, 11):

            if x + y != 0:

                my_list.append(False)

            else:

                my_list.append(True)

    #   appends above and if any False is in the list, prints False
    if False in my_list:

        print('False')

    else:

        print('True')

    #   symmetric property
    print('\n4c')

    my_list = []

    for x in range(-11, 11):

        for y in range(-11, 11):

            my_list.append([x, y])


    #   reverses list
    my_list2 = my_list[::-1]

    #   True if same
    if my_list == my_list2:

        print('True')

    else:

        print('False')

    #   asymmetric
    print('\n4d')

    #   False if symmetrical
    if my_list == my_list2:

        print('False')

    else:

        print('True')
        
    #    transitive
    print('\n4e')
    
    def transitive(arr):

        for i in range(len(arr)):
            for j in range(len(arr)):
                if arr[i][1] == arr[j][0]:
                    #    checks for existance
                    for k in range(len(arr)):
                        if arr[i][0] == arr[k][0] and arr[j][1] == arr[k][1]:
                            #    transitive condition is not satisfied
                            if arr[i][1] != arr[j][1]:
                                return False
        return True
    
    print(transitive(ordered_pairs))
    


if __name__ == '__main__':
    main()

