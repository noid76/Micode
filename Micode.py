#HI welcome to Micode code that base on data structecr and algorithm
#Remember ! this is not for kid begginer 
#This module is not intergrated with pip local or global pip
#you need to do it yourself
#This Code made by Farris Newton the main architect on this product

#Enjoy the coding


import numpy as np
import matplotlib.pyplot as plt
#library that will use


class Micode: 
    def __init__(self):
        self.version = 0.1
    def sorter(self, arr):
        n = len(arr)
        for i in range(n-1):
            swaped = False
            for j in range(n-i-1):
                if arr[j+1] < arr[j]:
                    swaped = True
                    arr[j+1], arr[j] = arr[j], arr[j+1]
            if not swaped:
                break
        return arr
    # Merge Sort
    def merge_sorter(self, arr):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        leftHalf = arr[:mid]
        rightHalf = arr[mid:]

        sortedLeft = self.merge_sorter(leftHalf)
        sortedRight = self.merge_sorter(rightHalf)

        return self.merge(sortedLeft, sortedRight)

    def Ascii(self):
        print("""

 ██████   ██████  ███                        █████         
░░██████ ██████  ░░░                        ░░███          
 ░███░█████░███  ████   ██████   ██████   ███████   ██████ 
 ░███░░███ ░███ ░░███  ███░░███ ███░░███ ███░░███  ███░░███
 ░███ ░░░  ░███  ░███ ░███ ░░░ ░███ ░███░███ ░███ ░███████ 
 ░███      ░███  ░███ ░███  ███░███ ░███░███ ░███ ░███░░░  
 █████     █████ █████░░██████ ░░██████ ░░████████░░██████ 
░░░░░     ░░░░░ ░░░░░  ░░░░░░   ░░░░░░   ░░░░░░░░  ░░░░░░  
                                                           
                                                           
                                                           

""")
    

    # Merge function
    def merge(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result
    def mcp(self, x, y):
        plt.plot(x,y)
        plt.show()
    