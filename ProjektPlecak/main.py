import time

from generator import save_data, read_data
from algorytmy import brute_force, dynamic
from wykresy import save_plot_n, save_plot_c



print("TEST 1: Different n")

n_list = list(range(2, 21, 2)) 
time_brute_n = []
time_dyn_n = []

for n in n_list:
    save_data(50, n)
    c, n, weights, values = read_data()
    
    start = time.time()
    brute_force(c, weights, values, n)
    time_brute_n.append(time.time() - start)
    
    start = time.time()
    dynamic(c, weights, values, n)
    time_dyn_n.append(time.time() - start)
    print(f"  n = {n}")


print("\nTEST 2: Different c")

c_list = list(range(20, 201, 20)) 
time_brute_c = []
time_dyn_c = []

for c_test in c_list:
    save_data(c_test, 18)
    c, n, weights, values = read_data()
    
    start = time.time()
    brute_force(c, weights, values, n)
    time_brute_c.append(time.time() - start)
    
    start = time.time()
    dynamic(c, weights, values, n)
    time_dyn_c.append(time.time() - start)
    print(f"  c = {c_test}")


print("\nPlots:")
save_plot_n(n_list, time_brute_n, time_dyn_n)
save_plot_c(c_list, time_brute_c, time_dyn_c)

print("The End")
