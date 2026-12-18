import matplotlib.pyplot as plt

def save_plot_n(n_list, time_brute_n, time_dyn_n):
    print("Plot n start")
    plt.figure()
    plt.plot(n_list, time_brute_n, label="Brute Force", marker="o", color="red")
    plt.plot(n_list, time_dyn_n, label="Dynamic", marker="o", color="blue")
    plt.xticks(n_list)
    plt.title("t/n (c=50)")
    plt.legend()
    plt.savefig("fig/plot_n.png")
    plt.close()
    print("Plot n done")

def save_plot_c(c_list, time_brute_c, time_dyn_c):
    print("Plot c start")
    plt.figure()
    plt.plot(c_list, time_brute_c, label="Brute Force", marker="o", color="red")
    plt.plot(c_list, time_dyn_c, label="Dynamic", marker="o", color="blue")
    plt.xticks(c_list)
    plt.title("t/c (n=18)")
    plt.legend()
    plt.savefig("fig/plot_c.png")
    plt.close()
    print("Plot c done")
