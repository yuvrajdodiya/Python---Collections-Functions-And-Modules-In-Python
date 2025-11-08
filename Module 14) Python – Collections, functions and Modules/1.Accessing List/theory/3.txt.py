"""• Slicing a list: accessing a range of elements.

        my_slicing = [start : end : step]

start : The index where the slice begins. The character at this index
is included in the result.

end : The index where the slice ends. The character at this index is
not included in the result.

step : The step value determines how many characters to skip. The
default is 1 
"""

my_list = ['anjali ','om ','harsh','yuvraj']
print(my_list[1:3])
print(my_list[:3])
print(my_list[::2])