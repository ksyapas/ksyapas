from calc.arrays import generate_array
from calc.sorting import bubble_sort, selection_sort, insertion_sort, counting_sort, quick, merge, heap
import time

a=generate_array(5000, -100, 100)
def new_func(func):
    b=a.copy()
    print(b[0], b[1], b[2], b[-1], b[-2], b[-3])    
    c=time.perf_counter()
    func(b)
    c=time.perf_counter() - c
    print(b[0], b[1], b[2], b[-1], b[-2], b[-3])
    print(func, "=", c)

new_func(counting_sort)
new_func(bubble_sort)
new_func(selection_sort)
new_func(counting_sort)
new_func(insertion_sort)
new_func(quick)
new_func(merge)
new_func(heap)