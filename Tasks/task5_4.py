#tuples 2
my_tuple = ('a' , 'b' , 'c' , 'd' , 'd')
print(my_tuple.index('b'))
print(my_tuple.count('d'))

my_list = list(my_tuple)
my_list.append('e')
my_tuple=tuple(my_list)
print(my_tuple)