import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Cấu hình đường dẫn file (Sửa lại tên file C nếu cần)
PY_FILE = "../Code/benchmark_python_results.csv"
C_FILE = "../Code/benchmark_c_results.csv"

# 2. Đọc dữ liệu và tính toán thống kê (Mean, SD, Ratio)
df_py = pd.read_csv(PY_FILE)
df_c = pd.read_csv(C_FILE)

stats_py = df_py.groupby(["Algorithm", "Input_Size"])["Time_Seconds"].agg(
    Py_Mean="mean", Py_SD="std"
).reset_index()

stats_c = df_c.groupby(["Algorithm", "Input_Size"])["Time_Seconds"].agg(
    C_Mean="mean", C_SD="std"
).reset_index()

summary = pd.merge(stats_py, stats_c, on=["Algorithm", "Input_Size"])
summary["Ratio_Py_to_C"] = summary["Py_Mean"] / summary["C_Mean"]

# Xuất bảng số liệu tổng hợp ra CSV và in ra màn hình để tiện tra cứu khi viết Results
summary.to_csv("summary_statistics.csv", index=False)
print("=== BẢNG THỐNG KÊ TỔNG HỢP (MEAN, SD, RATIO) ===")
print(summary.to_string(index=False))

# 3. Thiết lập phong cách biểu đồ chuẩn APA 7
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 12,
    "legend.fontsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# Hàm hỗ trợ vẽ biểu đồ từng thuật toán
def plot_algorithm(alg_name, filename, log_x=True, xlabel="Input Size (n)"):
    sub = summary[summary["Algorithm"] == alg_name].sort_values("Input_Size")
    
    fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=300)
    
    # Vẽ đường Python
    ax.errorbar(
        sub["Input_Size"], sub["Py_Mean"], yerr=sub["Py_SD"],
        fmt="-o", color="#1f77b4", linewidth=2, markersize=6,
        capsize=4, label="Python (CPython 3.15.2)"
    )
    
    # Vẽ đường C
    ax.errorbar(
        sub["Input_Size"], sub["C_Mean"], yerr=sub["C_SD"],
        fmt="--s", color="#d62728", linewidth=2, markersize=6,
        capsize=4, label="C (Apple Clang 21.0.0 -O2)"
    )
    
    if log_x:
        ax.set_xscale("log")
    ax.set_yscale("log")
    
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Mean Execution Time (Seconds, Log Scale)")
    ax.grid(True, which="major", linestyle="--", alpha=0.5)
    ax.legend(frameon=False, loc="upper left")
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()
    print(f"Đã xuất biểu đồ: {filename}")

# Xuất Figure 1, 2, 3
plot_algorithm("Linear Search", "Figure1_Linear_Search.png", log_x=True, xlabel="Input Size n (Log Scale)")
plot_algorithm("Merge Sort", "Figure2_Merge_Sort.png", log_x=True, xlabel="Input Size n (Log Scale)")
plot_algorithm("Fibonacci Recursion", "Figure3_Fibonacci.png", log_x=False, xlabel="Input Size n (Linear Scale)")

# 4. Xuất Figure 4: Tỷ lệ Python / C qua các thuật toán
fig, ax = plt.subplots(figsize=(8, 4.8), dpi=300)

alg_styles = {
    "Linear Search": ("-o", "#2ca02c", "Linear Search (n = 100 to 10^7)"),
    "Merge Sort": ("--s", "#ff7f0e", "Merge Sort (n = 100 to 10^7)"),
    "Fibonacci Recursion": (":^", "#9467bd", "Recursive Fibonacci (n = 5 to 35)")
}

for alg, (style, color, label) in alg_styles.items():
    sub = summary[summary["Algorithm"] == alg].sort_values("Input_Size")
    # Dùng chỉ số bước tăng (Step 1, 2, 3...) trên trục hoành để đặt chung 3 thuật toán lên cùng 1 khung hình
    steps = np.arange(1, len(sub) + 1)
    ax.plot(steps, sub["Ratio_Py_to_C"], style, color=color, linewidth=2, markersize=6, label=label)

ax.set_xticks(range(1, 8))
ax.set_xticklabels([f"Level {i}" for i in range(1, 8)])
ax.set_xlabel("Scaling Input Level (Lowest to Highest Tested n)")
ax.set_ylabel("Execution Time Ratio (Python / C)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend(frameon=False, loc="best")

plt.tight_layout()
plt.savefig("Figure4_Speedup_Ratio.png", dpi=300)
plt.close()
print("Đã xuất biểu đồ: Figure4_Speedup_Ratio.png")