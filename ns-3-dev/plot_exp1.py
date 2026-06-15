import pandas as pd
import matplotlib.pyplot as plt
import glob
import os

# --- 1. 数据准备 ---
# 获取仿真数据
files = glob.glob("results_*.csv")
theory_df = pd.read_csv("theory_exp1.csv")

# 确保理论数据中的距离与吞吐量对应（如果theory_df中没有吞吐量列，需要添加）
# 根据之前计算的理论值
theory_throughput = {
    'Friis_Throughput_Mbps': [103.2, 103.2, 82.6, 74.3, 61.9, 55.7, 49.5, 49.5],
    'LogDistance_Throughput_Mbps': [103.2, 61.9, 37.2, 24.8, 12.4, 6.2, 0, 0],
    'ThreeGppUmi_Throughput_Mbps': [103.2, 103.2, 103.2, 103.2, 103.2, 103.2, 103.2, 103.2]
}

for col, values in theory_throughput.items():
    if col not in theory_df.columns:
        theory_df[col] = values

# 辅助函数：提取模型名称
def get_model_name(filename):
    base = os.path.basename(filename)
    # 处理不同的命名格式
    if 'Friis' in base:
        return 'Friis'
    elif 'LogDistance' in base:
        return 'LogDistance'
    elif 'ThreeGppUmi' in base:
        return '3GPP UMi'
    else:
        return base.split('ns3::')[-1].replace('PropagationLossModel.csv', '').replace('.csv', '')

# --- 2. SNR 绘图函数 ---
def plot_snr_sim_only():
    plt.figure(figsize=(10, 6))
    for file in files:
        df = pd.read_csv(file)
        model_name = get_model_name(file)
        # 兼容列名（仿真数据可能用Dist或Distance）
        dist_col = 'Dist' if 'Dist' in df.columns else 'Distance' if 'Distance' in df.columns else 'distance'
        snr_col = 'SNR' if 'SNR' in df.columns else 'snr'
        plt.plot(df[dist_col], df[snr_col], marker='o', markersize=4, linewidth=2, label=f'Sim: {model_name}')
    plt.title('Simulation Results: SNR vs Distance', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('SNR (dB)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_SNR_sim_only.png', dpi=300)
    plt.close()

def plot_snr_theory_only():
    plt.figure(figsize=(10, 6))
    plt.plot(theory_df['Distance_m'], theory_df['Friis_SNR_dB'], 'o-', linewidth=2, markersize=6, label='Friis (Theory)')
    plt.plot(theory_df['Distance_m'], theory_df['LogDistance_SNR_dB'], 's-', linewidth=2, markersize=6, label='Log-Distance (Theory)')
    plt.plot(theory_df['Distance_m'], theory_df['ThreeGppUmi_SNR_dB'], '^-', linewidth=2, markersize=6, label='3GPP UMi (Theory)')
    plt.title('Theoretical Baseline: SNR vs Distance', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('SNR (dB)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_SNR_theory_only.png', dpi=300)
    plt.close()

def plot_snr_combined():
    plt.figure(figsize=(12, 7))
    # 绘制理论线（虚线）
    plt.plot(theory_df['Distance_m'], theory_df['Friis_SNR_dB'], 'b--', linewidth=2, alpha=0.7, label='Theory: Friis', marker='o', markersize=4)
    plt.plot(theory_df['Distance_m'], theory_df['LogDistance_SNR_dB'], 'g--', linewidth=2, alpha=0.7, label='Theory: Log-Distance', marker='s', markersize=4)
    plt.plot(theory_df['Distance_m'], theory_df['ThreeGppUmi_SNR_dB'], 'r--', linewidth=2, alpha=0.7, label='Theory: 3GPP UMi', marker='^', markersize=4)
    # 叠加仿真点（实线）
    colors = {'Friis': 'blue', 'LogDistance': 'green', '3GPP UMi': 'red'}
    for file in files:
        df = pd.read_csv(file)
        model_name = get_model_name(file)
        dist_col = 'Dist' if 'Dist' in df.columns else 'Distance' if 'Distance' in df.columns else 'distance'
        snr_col = 'SNR' if 'SNR' in df.columns else 'snr'
        color = colors.get(model_name, 'black')
        plt.plot(df[dist_col], df[snr_col], color=color, linewidth=1.5, marker='x', markersize=3, 
                label=f'Sim: {model_name}', alpha=0.8)
    plt.title('Combined Analysis: Simulation vs Theoretical SNR', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('SNR (dB)', fontsize=12)
    plt.legend(fontsize=10, loc='best')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_SNR_combined_analysis.png', dpi=300)
    plt.close()

# --- 3. Throughput 绘图函数 ---
def plot_throughput_sim_only():
    plt.figure(figsize=(10, 6))
    for file in files:
        df = pd.read_csv(file)
        model_name = get_model_name(file)
        dist_col = 'Dist' if 'Dist' in df.columns else 'Distance' if 'Distance' in df.columns else 'distance'
        # 仿真数据中的吞吐量列名可能是 Throughput 或 throughput
        thr_col = 'Throughput' if 'Throughput' in df.columns else 'throughput' if 'throughput' in df.columns else 'Throughput_Mbps'
        plt.plot(df[dist_col], df[thr_col], marker='o', markersize=4, linewidth=2, label=f'Sim: {model_name}')
    plt.title('Simulation Results: Throughput vs Distance', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('Throughput (Mbps)', fontsize=12)
    plt.ylim(bottom=0)  # 吞吐量非负
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_Throughput_sim_only.png', dpi=300)
    plt.close()

def plot_throughput_theory_only():
    plt.figure(figsize=(10, 6))
    plt.plot(theory_df['Distance_m'], theory_df['Friis_Throughput_Mbps'], 'o-', linewidth=2, markersize=6, label='Friis (Theory)')
    plt.plot(theory_df['Distance_m'], theory_df['LogDistance_Throughput_Mbps'], 's-', linewidth=2, markersize=6, label='Log-Distance (Theory)')
    plt.plot(theory_df['Distance_m'], theory_df['ThreeGppUmi_Throughput_Mbps'], '^-', linewidth=2, markersize=6, label='3GPP UMi (Theory)')
    plt.title('Theoretical Baseline: Throughput vs Distance', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('Throughput (Mbps)', fontsize=12)
    plt.ylim(bottom=0)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_Throughput_theory_only.png', dpi=300)
    plt.close()

def plot_throughput_combined():
    plt.figure(figsize=(12, 7))
    # 绘制理论线（虚线）
    plt.plot(theory_df['Distance_m'], theory_df['Friis_Throughput_Mbps'], 'b--', linewidth=2, alpha=0.7, 
             label='Theory: Friis', marker='o', markersize=4)
    plt.plot(theory_df['Distance_m'], theory_df['LogDistance_Throughput_Mbps'], 'g--', linewidth=2, alpha=0.7, 
             label='Theory: Log-Distance', marker='s', markersize=4)
    plt.plot(theory_df['Distance_m'], theory_df['ThreeGppUmi_Throughput_Mbps'], 'r--', linewidth=2, alpha=0.7, 
             label='Theory: 3GPP UMi', marker='^', markersize=4)
    # 叠加仿真点（实线）
    colors = {'Friis': 'blue', 'LogDistance': 'green', '3GPP UMi': 'red'}
    for file in files:
        df = pd.read_csv(file)
        model_name = get_model_name(file)
        dist_col = 'Dist' if 'Dist' in df.columns else 'Distance' if 'Distance' in df.columns else 'distance'
        thr_col = 'Throughput' if 'Throughput' in df.columns else 'throughput' if 'throughput' in df.columns else 'Throughput_Mbps'
        color = colors.get(model_name, 'black')
        plt.plot(df[dist_col], df[thr_col], color=color, linewidth=1.5, marker='x', markersize=3, 
                label=f'Sim: {model_name}', alpha=0.8)
    plt.title('Combined Analysis: Simulation vs Theoretical Throughput', fontsize=14, fontweight='bold')
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('Throughput (Mbps)', fontsize=12)
    plt.ylim(bottom=0)
    plt.legend(fontsize=10, loc='best')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('exp1_distance_vs_Throughput_combined_analysis.png', dpi=300)
    plt.close()

# --- 4. 执行所有绘图 ---
if __name__ == "__main__":
    print("正在生成SNR图表...")
    plot_snr_sim_only()
    plot_snr_theory_only()
    plot_snr_combined()
    
    print("正在生成Throughput图表...")
    plot_throughput_sim_only()
    plot_throughput_theory_only()
    plot_throughput_combined()
    
    print("所有图表已生成:")
    print("  1. exp1_distance_vs_SNR_sim_only.png")
    print("  2. exp1_distance_vs_SNR_theory_only.png")
    print("  3. exp1_distance_vs_SNR_combined_analysis.png")
    print("  4. exp1_distance_vs_Throughput_sim_only.png")
    print("  5. exp1_distance_vs_Throughput_theory_only.png")
    print("  6. exp1_distance_vs_Throughput_combined_analysis.png")