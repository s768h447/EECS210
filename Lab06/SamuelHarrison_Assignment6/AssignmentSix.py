#!/usr/bin/env python
# coding: utf-8

# In[79]:


#    Samuel Harrison
#    EECS 210 Assignment 6
#    3/19/23
#    given a sudoku puzzle, recursively brute force the answer for said puzzle
#    Inputs: given puzzle in .txt file
#    Output: .txt file name, unsolved puzzle, solved puzzle
import numpy as np


# In[80]:


def file_to_matrix(file_name):   
    #    uses numpy to convert given text file into a numpy array
    matrix = np.loadtxt(file_name, dtype = 'str')

    return matrix


# In[81]:


def rec_solve(board):
    #    checks for completion
    if is_complete(board):
        return board

    #    finds next empty cell
    row, col = find_empty_cell(board)

    #    trys every number in board
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            #    fills the cell
            board[row][col] = num

            #    recursively solves
            result = rec_solve(board)
            if result is not None:
                return result

            #    if failed, tries a new number
            board[row][col] = 0

    #    if none work, returns None
    return None

def is_complete(board):
    #    checks for completion
    return np.all(board != 0)


def find_empty_cell(board):
    #    finds empty
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None, None


def is_valid(board, row, col, num):
    #    checks if everything is valid
    if num in board[row, :] or num in board[:, col] or num in board[(row // 3) * 3:(row // 3) * 3 + 3, (col // 3) * 3:(col // 3) * 3 + 3]:
        return False
    
    return True


# In[82]:


def sudoku_solver(file_name):
    #    accesses file_to_matrix function
    matrix = file_to_matrix(file_name)
        
    #    converts a numpy matrix from an array of strings to an array of integers
    #    this statement replaces all '_' with '0' and the next converts all to int16  
    matrix[matrix == '_'] = '0'
        
    matrix = matrix.astype(np.int16)
    
    print(matrix, '\n')
    
    #    example:
    #    [[5 0 0 0 0 0 1 7 0]
    #     [1 0 6 5 0 9 0 4 0]
    #     [4 7 2 1 0 6 0 0 0]
    #     [9 0 0 0 0 0 5 0 0]
    #     [0 1 8 0 9 5 4 0 0]
    #     [6 0 0 4 0 2 3 8 9]
    #     [0 4 0 0 0 0 9 3 0]
    #     [0 9 0 7 0 3 0 5 0]
    #     [2 6 3 9 5 8 7 1 4]]
                
    #matrix = matrix.tolist()
        
    #    starts recursive function
    print(rec_solve(matrix))


# In[83]:


def main(): 
    
    file_name = input('Input File Name: ')
    
    print(file_name, '\n')
    
    sudoku_solver(file_name) 
    #sudoku_solver('puzzle2.txt')


# In[84]:


#    runs main
if '__main__' == __name__:
    main()

