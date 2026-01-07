#!/usr/bin/env python
# coding: utf-8

# In[541]:


#    Samuel Harrison 
#    EECS 210 Assignment 8
#    4/25/23
#    takes in vertices and edges and finds the degrees to find out the following outputs
#    input(s): vertices, edges, coordinates
#    output(s): vertices, is it an euler circuit, odd degrees, it is a hamilton circuit
import itertools


# In[542]:


def degrees(edges):
    #    finds vertex in dictionary key and creates a dictionary with the degree of each vertex
    degree_dict = {}
        
    for vertex in edges:
        degree_dict[vertex] = len(edges[vertex])  
        
    return degree_dict


# In[543]:


def euler_circuit(edges, degrees):  
    if len(edges) < 2:
        #    confirms that there are at least 2 vertices within the connected graph        
        return False
        
    else:
        #    list comprehension to find out if the given degrees make a euler circuit
        #    if all degrees are even, it is an euler circuit
        return True if all(degrees[vertex] % 2 == 0 for vertex in degrees) else False


# In[544]:


def graph(coordinates, count):    
#    prevents infinite recursion by returning once the whole graph is printed
    if max(coordinates.values())[0] < count :
        return
    
    #    appends all values of row n into the same list to be joined then printed
    row = []
    
    for values in coordinates:
        if coordinates[values][0] == count:
            row.append(values)
            
    print(" - ".join(row))
                
    return graph(coordinates, count + 1) 


# In[545]:


def euler(edges, coordinates):
    #    uses the degrees function
    degree_dict = degrees(edges)
    
    #    determines if the given connected graph is an euler circuit
    if euler_circuit(edges, degree_dict): 
        print('Is an Euler Circuit')
        
        #    creates an ASCII graph of the euler circuit
        graph(coordinates, 1)
    
    else:
        print('Is Not an Euler Circuit')
        
        #    finds all odd degrees and puts them in a dictionary
        odd_degrees = {}
        
        for vertex in degree_dict:
            if degree_dict[vertex] % 2 == 1:
                odd_degrees[vertex] = degree_dict[vertex]
        
        #    prints out odd degrees when not an euler circuit
        print(f'Odd Degrees: {", ".join(odd_degrees.keys())}')


# In[546]:


def q1():
    #    1a
    edges = {
        'c': ('a', 'a', 'd'), 
        'a': ('c', 'c', 'd', 'b', 'b'), 
        'd': ('c', 'a', 'b'),
        'b': ('a', 'a', 'd')
    }    
    
    coordinates = {
        'c': (1, 1), 
        'a': (2, 1), 
        'd': (2, 2),
        'b': (3, 1)
    }     
    
    print('1a)')
    euler(edges, coordinates)
    
    #    1b
    edges = {
        'a': ('b', 'd'), 
        'b': ('a', 'c', 'd', 'e'), 
        'c': ('b', 'f'),
        'd': ('a', 'b', 'e', 'g'),
        'e': ('b', 'd', 'f', 'h'),
        'f': ('c', 'e', 'h', 'i'),
        'g': ('d', 'h'),
        'h': ('e', 'g', 'f', 'i'),
        'i': ('h', 'f')
    }
    
    coordinates = {
        'a': (1, 1), 
        'b': (1, 2), 
        'c': (1, 3),
        'd': (2, 1),
        'e': (2, 2),
        'f': (2, 3),
        'g': (3, 1),
        'h': (3, 2),
        'i': (3, 3)
    }
    
    print('1b)')
    euler(edges, coordinates)
    print('\n')


# In[547]:


def dirac(edges):
    #    finds degrees
    degree_dict = degrees(edges)
    
    yesno = []
    
    #    finds amount of vertices
    vcount = float(len(edges))
    
    #    determins if all degrees are >= to the amount of vertices divided  by 2
    yesno.append(True) if all(degree_dict[vertex] >= vcount / 2 for vertex in degree_dict) else yesno.append(False)
    
    #    makes sure there are more than 3 vertices
    if vcount > 3 and yesno[0]:
        print('Is a Hamilton Circuit')
        
    else:
        print('Is Not a Hamilton Circuit')


# In[548]:


def q2():
    #    2a
    print('2a)')
    
    #    G1
    print('G1')
    
    edges = {
        'a': ('b', 'c', 'e'), 
        'b': ('a', 'c', 'e'), 
        'c': ('a', 'b', 'd', 'e'),
        'd': ('c', 'e'),
        'e': ('a', 'b', 'c', 'd'),
    }  
    
    dirac(edges)
    
    #    G2
    print('G2')
    
    edges = {
        'a': ('b'), 
        'b': ('c', 'd'), 
        'c': ('b', 'd'),
        'd': ('b', 'c')
    }      
    
    dirac(edges)
    
    #    G3
    print('G3')
    
    edges = {
        'a': ('b'), 
        'b': ('a', 'c', 'g'), 
        'c': ('b', 'd', 'e'),
        'd': ('c'),
        'e': ('c', 'f', 'g'),
        'f': ('e')
    }
    
    dirac(edges)
    
    #    2b
    edges = {
        'a': ('b', 'c'), 
        'b': ('a', 'c'), 
        'c': ('a', 'b', 'f'),
        'd': ('e', 'f'),
        'e': ('d', 'f'),
        'f': ('c', 'd', 'e')
    }
    
    print('2b)')
    dirac(edges)
    print('\n')


# In[549]:


#    returns pairs of all possible combinations of vertices
def vertex_pairs(vertices):
    return list(itertools.combinations(vertices, 2))


# In[550]:


def ore(edges):
    #    finds all vertices
    vertices = list(edges.keys())
    
    #    finds degrees
    degree_dict = degrees(edges)
    
    #   finds amount of vertices
    vcount = float(len(edges))
    
    #    finds all vertex pairings
    pairs = vertex_pairs(vertices)
    
    nonadj = []
    
    #    finds all non adjacent pairs
    if vcount > 3:
        for pair in pairs:
            if pair[1] not in edges[pair[0]]:
                nonadj.append(pair)
    
        #    finds if all non adj pairs follow ores theorem
        print('Is a Hamilton Circuit' if all(degree_dict[pair[0]] + degree_dict[pair[1]] >= vcount for pair in nonadj) else 'Is Not a Hamilton Circuit')
        
        return
    
    else:
        print('Is Not a Hamilton Circuit')
        
        return
        


# In[551]:


def q3():
    #    3a
    print('3a)')
    
    #    G1
    print('G1')
    
    edges = {
        'a': ('b', 'c', 'e'), 
        'b': ('a', 'c', 'e'), 
        'c': ('a', 'b', 'd', 'e'),
        'd': ('c', 'e'),
        'e': ('a', 'b', 'c', 'd'),
    }  
    
    ore(edges)
    
    #    G2
    print('G2')
    
    edges = {
        'a': ('b'), 
        'b': ('c', 'd'), 
        'c': ('b', 'd'),
        'd': ('b', 'c')
    }      
    
    ore(edges)
    
    #    G3
    print('G3')
    
    edges = {
        'a': ('b'), 
        'b': ('a', 'c', 'g'), 
        'c': ('b', 'd', 'e'),
        'd': ('c'),
        'e': ('c', 'f', 'g'),
        'f': ('e')
    }
    
    ore(edges)
    
    #    3b
    edges = {
        'a': ('b', 'c'), 
        'b': ('a', 'c'), 
        'c': ('a', 'b', 'f'),
        'd': ('e', 'f'),
        'e': ('d', 'f'),
        'f': ('c', 'd', 'e')
    }
    
    print('3b)')
    ore(edges) 
    print('\n')


# In[552]:


def nim(piles):
    nim_sum = 0
    
    #    finds the XOR of all pile sizes
    for pile in piles:
        nim_sum ^= pile

    #    uses XOR to find a pile where the length and nim_sum are less than the pile size
    for i in range(len(piles)):
        if piles[i] ^ nim_sum < piles[i]:  
            if piles[i] > 2:
                piles[i] = 2 
                
            return i

    #    returns if no possible move
    return -1


# In[553]:


def q4():
    
    #    4a
    print('4a)')
    
    piles = [4, 2, 1]
    
    new_piles = list(piles)
    
    best_move = nim(piles)
    
    new_piles[best_move] = new_piles[best_move] - piles[best_move]
    print("The best move is to take", piles[best_move], "rock(s) from pile", best_move)
    print(new_piles)  # MAKEY RECURSEIVY   
    
    
    #    4b
    print('4b)')
    


# In[554]:


def main():
    #q1()
    #q2()
    #q3()
    q4()


# In[555]:


#    runs main
if '__main__' == __name__:
    main()

