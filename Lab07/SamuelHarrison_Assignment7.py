#!/usr/bin/env python
# coding: utf-8

# In[151]:


#    Samuel Harrison 
#    EECS 210 Assignment 7
#    4/11/23
#    brief description
#    input(s): items, groups, max items, items per group, final values
#    output(s): number of ways where (...) happens
import math


# In[152]:


def dis_to_dis(dataList): 
    if dataList[2] != 0:
        #    saves previous max item for formula
        prevMaxItem = dataList[0]
    
        #    reduces items equal to items per group
        dataList[0] -= dataList[1]
        
        #    reduces groups
        dataList[2] -= 1
              
        #    does formula (n!)/(n1!n2!...nk!)
        if dataList[3] == 0:
            dataList[3] = math.factorial(prevMaxItem)/(math.factorial(dataList[0])*math.factorial(dataList[1]))
            
        else: 
            dataList[3] *= math.factorial(prevMaxItem)/(math.factorial(dataList[0])*math.factorial(dataList[1]))
            
        return dis_to_dis(dataList)
    
    #    used after recursion is complete
    return dataList[3]


# In[153]:


def indis_to_dis(dataList):
    #    turns dataList into a combination with both added - 1 to make the groups account for the dividers
    C = [dataList[0] + dataList[1] - 1, dataList[0]]
    
    #    n!/((n-r)!r!)
    return math.factorial(C[0])/(math.factorial(C[0]-C[1])*math.factorial(C[1]))


# In[154]:


def dis_to_indis(dataList):
    #    turns dataList into a combination with both added - 1 to make the groups account for the dividers
    C = [dataList[0] + dataList[1] - 1, dataList[0]]
    
    if dataList[0] == 0:
        return 0
    
    else:
        dataList[0] -= 1
    
    #    n!/((n-r)!r!)
    return math.factorial(C[0])/(math.factorial(C[0]-C[1])*math.factorial(C[1]))    


# In[155]:


def indis_to_indis(dataList):
    #    returns when 1
    if dataList[1] == 1:
        return 1
    
    #    returns when 0
    elif dataList[0] == 0:
        return 1
    
    #    returns when less than 0
    elif dataList[0] < 0:
        return 0
   
    #    recursively (x - y, y) + (x, y - 1)
    else:
        return indis_to_indis([dataList[0] - dataList[1], dataList[1]]) + indis_to_indis([dataList[0], dataList[1] - 1])
    


# In[156]:


def q1():    
    #    max items, items per group, groups, final value    
    print(f'1a) {dis_to_dis([52, 5, 4, 0])}')
    
    #    max issues, issues per box, boxes, final value
    print(f'1b) {dis_to_dis([40, 10, 4, 0])}')  


# In[157]:


def q2():
    #    items, bins
    print(f'2a) {indis_to_dis([10, 8])}')
    
    #    items, bins
    print(f'2b) {indis_to_dis([12, 6])}')


# In[158]:


def q3():
    #    items, groups
    print(f'3a) {dis_to_indis([4, 3]) - 1}' )

    #    items, groups
    print(f'3b) {dis_to_indis([5, 4]) - 1}')


# In[159]:


def q4():
    #    items, groups
    print(f'4a) {indis_to_indis([6, 4])}')
    
    #    items, groups    
    print(f'4b) {indis_to_indis([5, 3])}')


# In[160]:


def main():
    q1()
    q2()
    q3()
    q4()


# In[161]:


#    runs main
if '__main__' == __name__:
    main()

