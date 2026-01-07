#!/usr/bin/env python
# coding: utf-8

# In[1570]:


#    Samuel Harrison
#    2/23/23
import numpy as np


# In[1571]:


def is_symmetric(R, e):
    for x in e:
        for y in e:
            if (x, y) in R and (y, x) not in R:
                return False
            
    return True


# In[1572]:


def symmetric_closure(R):
    Rc = set(R)
    
    for x, y in R:
        if (y, x) not in Rc:
            Rc.add((y, x))
            
    return Rc


# In[1573]:


def symmetric_test(R, e):
    if is_symmetric(R, e) == False:     
        print(symmetric_closure(R))
    
    else:
        #    ignores R* if not needed
        print('Closure Not Needed')


# In[1574]:


def string_to_list(string):
    string = string.replace("(", "").replace(")", "")
    
    items = string.split(",")
    
    result = [[int(items[i]), int(items[i+1])] for i in range(0, len(items), 2)]
    
    return result


# In[1575]:


def arr_to_matrix(arr, elems):
    new_arr = []
    
    #    iterates through given array
    for pair in arr:
        new_pair = []

        for l in pair:    
            #    if a variable is a letter, it converts it to an integer
            if type(l) is str:                
                new_pair.append(letter_to_number(l) - 1)
            
            #    if l is not a letter, it is appended normally
            else:
                new_pair.append(l - 1)
        
        #    appends pair to array
        new_arr.append(new_pair)
    
    #    defines matrix size
    matrix_size = 0
    
    strtype = False
    
    #    tells further code if the elements are letters or integers
    for elem in elems:
        if type(elem) is str:
            strtype = True     
    
    #   converts elements to numbers, and keeps largest for matrix size
    if strtype == True:
        for elem in elems:
            if letter_to_number(elem) > matrix_size: 
                matrix_size = letter_to_number(elem)
    
    #    same as above but only used if not strings         
    elif strtype == False:
        for elem in elems:
            if elem > matrix_size:
                matrix_size = elem    
    
    #    creates empty matrix
    matrix = np.zeros([matrix_size, matrix_size], dtype = int)
    
    #    puts elements in matrix    
    for pair in new_arr:
        np.put(matrix, coords_to_index(pair, matrix_size), 1)
    
    return matrix


# In[1576]:


#    turns coordinates into an index
def coords_to_index(coords, size):
    x, y = coords
    return y * size + x


# In[1577]:


#    converts lowercase letters to integers
def letter_to_number(l):
    return ord(l.lower()) - 96


# In[1578]:


#    fulfills closure of matrix for transitive property with recursion
def matrix_trans_rec(matrix):
    #    sets new_matrix equal to matrix squared, and if statement succeeds if matrix equals matrix squared
    if np.array_equal(new_matrix := np.dot(matrix, matrix), matrix):
        #    returns matrix if matrix squared equals zero, else recursively returns matrix squared 
        return np.dot(new_matrix, new_matrix) if np.array_equal(np.zeros(np.shape(new_matrix), dtype = int), new_matrix)  else new_matrix    

    else:
        #    if a number is bigger than 1, the matrix is also now transitive and is returned
        for x in matrix:
            for y in x:
                if int(y) > 1:
                    #    makes numbers bigger than 1 now 1
                    matrix[matrix > 1] = 1
                    
                    return matrix
                        
        #    if matrix squared does not equal matrix, recursively returns matrix squared
        return matrix_trans_rec(np.dot(matrix, matrix))


# In[1579]:


#    returns True if transitive
def is_trans(matrix):
    if np.array_equal(np.dot(matrix, matrix), matrix):
        print('True')
        return True
    
    else:
        print('False')
        return False


# In[1580]:


#    converts ordered pairs given to a list of ordered pairs
def R_conv():
    return string_to_list(input('Input Ordered Pairs; ex. (1,2),(2,2): '))


# In[1581]:


#    converts max element given to a list of elements
def e_conv():
    return list(range(1, int(input('Input Max Element: ')) + 1))    


# In[1582]:


def is_reflexive(matrix):
    diagonal = np.diagonal(matrix)
    return np.all(diagonal == 1)


# In[1583]:


#    finds reflexive closure for a matrix
def reflexive_closure(matrix, state):    
    if state == False:
        np.fill_diagonal(matrix, 1)
        
        print(matrix)
        
    elif state == True:
        print('Closure Not Needed')


# In[1584]:


def q1():
    print('1a')
    
    #    gets inputs
    R = R_conv()    
    e = e_conv() 

    #    reflexive
    print('\n1b')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
        
    #    reflexive closure
    print('\n1c')

    reflexive_closure(matrix, state)

    #    relation {(1, 1), (4, 4), (2, 2), (3, 3)} on set {1, 2, 3, 4}
    print('\n1d')
    
    R = [(1, 1), (4, 4), (2, 2), (3, 3)]
    e = (1, 2, 3, 4)
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    reflexive_closure(matrix, state)

    #    relation {(a, a), (c, c)} on set {a, b, c, d}
    print('\n1e')
    
    R = [("a", "a"), ("c", "c")]
    e = ("a", "b", "c", "d")
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
 
    reflexive_closure(matrix, state)


# In[1585]:


def q2():
    print('\n2a')
    
    #    gets inputs
    R = R_conv()    
    e = e_conv() 
    
    #    R is or is not reflexive 
    print('\n2b')
    
    print(is_symmetric(R, e))
    
     #    R* if it is not symmetric
    print('\n2c')

    symmetric_test(R, e)
        
    #    relation {(1, 2), (4, 4), (2, 1), (3, 3)} on set {1, 2, 3, 4}
    print('\n2d')
    
    R = {(1, 2), (4, 4), (2, 1), (3, 3)}
    e = {1, 2, 3, 4}
    
    print(is_symmetric(R, e))

    symmetric_test(R, e)
    
    #    relation {(1, 2), (3, 3)} on set {1, 2, 3, 4}
    print('\n2e')
    
    R = {(1, 2), (3, 3)} 
    e = {1, 2, 3, 4}
    
    print(is_symmetric(R, e))

    symmetric_test(R, e)


# In[1586]:


def q3():
    print('\n3a')

    matrix = input('Input Ordered Pairs; ex. (1,2),(2,2): ')
    
    element = input('Input Max Element: ')
    
    matrix = string_to_list(matrix)

    elements = list(range(1, int(element) + 1))

    print('\n3b')

    trans = is_trans(matrix)

    print('\n3c')
    if trans == False: 
        print(matrix_trans_rec(arr_to_matrix(matrix, elements)))

    else:
        print('Closure Not Needed')

    #    given array and elements
    print('\n3d')

    arr = (['a', 'b'], ['d', 'd'], ['b', 'c'], ['a', 'c'])
    elements = {'a', 'b', 'c', 'd', 'e'}

    matrix = arr_to_matrix(arr, elements)    

    print(matrix_trans_rec(matrix))

    #    given array and elements
    print('\n3e')
    
    arr = [(1, 1), (1, 3), (2, 2), (3, 1), (3, 2)]
    elements = {1, 2, 3}

    matrix = arr_to_matrix(arr, elements)

    print(matrix_trans_rec(matrix))


# In[1587]:


def q4():
    print('\n4a')
    
    #    gets inputs
    R = R_conv()    
    e = e_conv() 
    
    print('\n4b')

    if is_reflexive(arr_to_matrix(R, e)) or is_symmetric(R, e) or is_trans(matrix) == True:
        print('Is an Equivalence Relation')
    
    else:
        print('Is not an Equivalence Relation')   
    
    print('\n4c')
    
    #    reflexive
    print('Reflexive Property')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    #    symmetric
    print('Symmetric Property')
    
    print(is_symmetric(R, e))
   
    #    transitive
    print('Transitive Property')
    
    trans = is_trans(matrix)
    
    print('\n4d')
    
    R = [(1,1),(2,2),(2,3)]
    e = {1,2,3}
    
    if is_reflexive(arr_to_matrix(R, e)) or is_symmetric(R, e) or is_trans(matrix) == True:
        print('Is an Equivalence Relation')
    
    else:
        print('Is not an Equivalence Relation')   
        
    #    reflexive
    print('Reflexive Property')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    #    symmetric
    print('Symmetric Property')
    
    print(is_symmetric(R, e))
   
    #    transitive
    print('Transitive Property')
    
    trans = is_trans(matrix)
    
    print('\n4e')
    
    R = [("a","a"),("b","b"),("c","c"),("b","c"),("c","b")]
    e = {"a","b","c"}
    
    if is_reflexive(arr_to_matrix(R, e)) or is_symmetric(R, e) or is_trans(matrix) == True:
        print('Is an Equivalence Relation')
    
    else:
        print('Is not an Equivalence Relation')
    
    #    reflexive
    print('Reflexive Property')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    #    symmetric
    print('Symmetric Property')
    
    print(is_symmetric(R, e))
   
    #    transitive
    print('Transitive Property')
    
    trans = is_trans(matrix)


# In[1588]:


def q5():
    print('\n5a and 5b')
    
    #    gets inputs
    R = R_conv()
    e = e_conv()
    
    matrix = arr_to_matrix(R, e)

    print('\n5c')
    
    if is_reflexive(arr_to_matrix(R, e)) and is_symmetric(R, e) and is_trans(matrix) == True:
        print('Is a Poset')
    
    else:
        print('Is not a Poset')   
        
    print('\n5d')
    
    #    reflexive
    print('Reflexive Property')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    #    symmetric
    print('Symmetric Property')
    
    print(is_symmetric(R, e))
   
    #    transitive
    print('Transitive Property')
    
    trans = is_trans(matrix)    
    
    print('\n5e')
    
    R = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 2), (3, 3)]
    e = {0, 1, 2, 3}
    
    if is_reflexive(arr_to_matrix(R, e)) and is_symmetric(R, e) and is_trans(matrix) == True:
        print('Is a Poset')
    
    else:
        print('Is not a Poset')    

    #    reflexive
    print('Reflexive Property')
    
    matrix = arr_to_matrix(R, e)
    
    print(state := is_reflexive(matrix))
    
    #    symmetric
    print('Symmetric Property')
    
    print(is_symmetric(R, e))
   
    #    transitive
    print('Transitive Property')
    
    trans = is_trans(matrix)       


# In[1589]:


def main():   
    #q1()
    
    #q2()
    
    #q3()

    q4()
    
    #q5()   


# In[1590]:


#    initializes main
if __name__ == '__main__':
    main()

