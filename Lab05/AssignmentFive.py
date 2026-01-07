#!/usr/bin/env python
# coding: utf-8

# In[630]:


#    Samuel Harrison
#    EECS 210 Assignment 5
#    3/10/23
#    Inputs: A, B, f as two lists of elements and a relation
#    Outputs: outputs if it is a function, surjective, injective, bijective, and it will output the inverse if bijective
#    the individual input for is_function is A, B, and f, is_bijective takes two boolean values,
#    while is_surjective and is_injective take f only
#    inputting gives all outputs applicable


# In[631]:


#    tests to see if relation is a function
def is_function(A, B, f):  
    #    for loops determine if f is out of range of A and B
    x_list = list()
    x_set = set()
    
    for pair in f:
        if pair[0] not in A:
            return False           
    
        if pair[1] not in B:
            return False
        
        #    adds values to a list and a set
        x_list.append(pair[0])
        x_set.add(pair[0])
    
    #    if the list and set are different lengths, it implies that there was a repeat value
    #    therefore failing the vertical line test
    if len(x_list) != len(x_set):
        return False
                
    return True


# In[632]:


#    tests to see if function is surjective by removing repeating values and comparing
def is_surjective(f):
    f_set = set()
    
    for pair in f:
        f_set.add(pair[0])
        
    if len(f_set) == len(f):
        return True
    
    return False


# In[633]:


#    tests to see if function is injective by removing repeating values and comparing
def is_injective(f):
    f_set = set()
    
    for pair in f:
        f_set.add(pair[1])
        
    if len(f_set) == len(f):
        return True
    
    return False


# In[634]:


#    tests to see if function is bijective by using an if statement with previous boolean values
def is_bijective(surjective, injective):
    if surjective and injective:
        return True
    
    return False


# In[635]:


#    inverses the function by switching both x and y in a new set
def inverse(f):
    f_inverse = set()
    
    for x, y in f:
        f_inverse.add((y, x))
        
    return f_inverse


# In[636]:


def split_to_set(values):
    return set(values.split(','))


# In[637]:


def split_to_lists(relation):
    #    splits list by commas
    relation = list(relation.split(','))
    
    my_list = []
    
    #    appends all elements to the new list without false parentheses
    for element in relation:
        my_list.append(element.strip('()'))
    
    count = 0
    saved_element = 0
    my_set = set()
    
    #    appends elements into groups of ordered pair tuples and adds the tuple to a set
    for element in my_list:
        count += 1
        
        if count == 2:
            my_set.add((saved_element, element))
            
            count = 0
        
        else:
            saved_element = element            
        
    return my_set


# In[638]:


def main():       
    #    example inputs of A and B: a,b,c,d
    A = split_to_set(input('Input Elements of A Separated by Commas: '))
    B = split_to_set(input('Input Elements of B Separated by Commas: '))
    
    #    example input of f: (a,x),(b,y)
    f = split_to_lists(input('Input Ordered Pairs of Elements Separated by Commas and Parentheses'))
    
    #    tests to see if relation is a function
    if is_function(A, B, f):
        print('f is a function')
        
        #    tests to see if function is surjective
        if surjective := is_surjective(f):
                print('f is surjective')
                
        else:
            print('f is not surjective')
        
        #    tests to see if function is injective
        if injective := is_injective(f):
                print('f is injective')
                
        else:
            print('f is not injective')
        
        #    tests to see if function is bijective
        if is_bijective(surjective, injective):
            print('f is bijective')
            
            print(f'Inverse: {inverse(f)}')
            
        else:
            print('f is not bijective')
        
    else:
        print('f is not a function')
            


# In[639]:


#    runs main
if '__main__' == __name__:
    main()