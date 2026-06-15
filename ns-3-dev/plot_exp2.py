import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体（如果系统缺少中文字体，可能需要指定字体路径，例如 'SimHei'）
plt.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei']
plt.rcParams['axes.unicode_minus'] = False

# 实验1：节点数量与吞吐量
df1 = pd.read_csv("nodes_results.csv")
plt.figure(figsize=(8, 6))
plt.plot(df1.iloc[:, 0], df1.iloc[:, 1], marker='o', linestyle='-', color='b', linewidth=2, markersize=8)
plt.title("实验1: 网络吞吐量与节点数量关系", fontsize=14, fontweight='bold')
plt.xlabel("节点数量 (个)", fontsize=12)
plt.ylabel("吞吐量 (Mbps)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("exp2_nodes_throughput.png", dpi=300)
print("实验1图表已保存为: exp1_nodes_throughput.png")
plt.show()

# 实验2：流量到达率与吞吐量
df2 = pd.read_csv("arrival_results.csv")
plt.figure(figsize=(8, 6))
plt.plot(df2.iloc[:, 0], df2.iloc[:, 1], marker='s', linestyle='-', color='r', linewidth=2, markersize=8)
plt.title("实验2: 网络吞吐量与流量到达率关系", fontsize=14, fontweight='bold')
plt.xlabel("流量到达率 (packets/s)", fontsize=12)
plt.ylabel("吞吐量 (Mbps)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("exp2_arrival_throughput.png", dpi=300)
print("实验2图表已保存为: exp2_arrival_throughput.png")
plt.show()

# 实验3：初始退避窗口与吞吐量
df3 = pd.read_csv("cwmin_results.csv")
plt.figure(figsize=(8, 6))
plt.plot(df3.iloc[:, 0], df3.iloc[:, 1], marker='^', linestyle='-', color='g', linewidth=2, markersize=8)
plt.title("实验3: 网络吞吐量与初始退避窗口关系", fontsize=14, fontweight='bold')
plt.xlabel("初始退避窗口 (CWmin)", fontsize=12)
plt.ylabel("吞吐量 (Mbps)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("exp2_cwmin_throughput.png", dpi=300)
print("实验3图表已保存为: exp3_cwmin_throughput.png")
plt.show()

# 实验4：最大退避次数与吞吐量
df4 = pd.read_csv("cwmax_results.csv")
plt.figure(figsize=(8, 6))
plt.plot(df4.iloc[:, 0], df4.iloc[:, 1], marker='d', linestyle='-', color='purple', linewidth=2, markersize=8)
plt.title("实验4: 网络吞吐量与最大退避次数关系", fontsize=14, fontweight='bold')
plt.xlabel("最大退避次数 (K)", fontsize=12)
plt.ylabel("吞吐量 (Mbps)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("exp2_cwmax_throughput.png", dpi=300)
print("实验4图表已保存为: exp4_cwmax_throughput.png")
plt.show()

print("\n所有图表已生成完毕！")