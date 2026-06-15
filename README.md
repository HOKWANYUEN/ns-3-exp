```markdown
# IEEE 802.11 DCF 协议仿真实验

本实验使用 NS-3 网络仿真器对 IEEE 802.11 无线局域网 DCF（分布式协调功能）协议进行仿真，研究网络参数对吞吐量的影响。

## 实验环境

- **仿真工具**：ns-3.42-dirty
- **Python版本**：Python 3.10.12
- **依赖库**：pandas, matplotlib

## 快速开始

### 1. 编译 NS-3 项目

```bash
./ns3 build
```

### 2. 运行仿真实验

```bash
# 运行实验1代码
./run_exp1.sh

# 运行实验2代码
./run_exp2.sh
```

### 3. 生成结果图表

```bash
# 生成实验1图表
python3 plot_exp1.py

# 生成实验2图表
python3 plot_exp2.py
```

## 实验结果输出

### 实验一输出文件

| 文件名 | 说明 |
|:---|:---|
| `results_ns3::FriisPropagationLossModel.csv` | Friis 传播损耗模型仿真结果 |
| `results_ns3::LogDistancePropagationLossModel.csv` | LogDistance 传播损耗模型仿真结果 |
| `results_ns3::ThreeGppUmiStreetCanyonPropagationLossModel.csv` | 3GPP UMi 街道峡谷模型仿真结果 |
| `theory_exp1.csv` | 实验一理论计算结果 |
| `exp1_distance_vs_SNR_combined_analysis.png` | 距离-SNR 综合对比图 |
| `exp1_distance_vs_SNR_sim_only.png` | 距离-SNR 仿真结果图 |
| `exp1_distance_vs_SNR_theory_only.png` | 距离-SNR 理论结果图 |
| `exp1_distance_vs_Throughput_combined_analysis.png` | 距离-吞吐量综合对比图 |
| `exp1_distance_vs_Throughput_sim_only.png` | 距离-吞吐量仿真结果图 |
| `exp1_distance_vs_Throughput_theory_only.png` | 距离-吞吐量理论结果图 |

### 实验二输出文件

| 文件名 | 说明 |
|:---|:---|
| `nodes_results.csv` | 节点数量实验原始数据 |
| `arrival_results.csv` | 流量到达率实验原始数据 |
| `cwmin_results.csv` | 初始退避窗口实验原始数据 |
| `cwmax_results.csv` | 最大退避次数实验原始数据 |
| `exp2_nodes_throughput.png` | 节点数量-吞吐量关系图 |
| `exp2_arrival_throughput.png` | 流量到达率-吞吐量关系图 |
| `exp2_cwmin_throughput.png` | 初始退避窗口-吞吐量关系图 |
| `exp2_cwmax_throughput.png` | 最大退避次数-吞吐量关系图 |

## 实验配置参数

| 参数 | 默认值 | 说明 |
|:---|:---:|:---|
| nWifi | 20 | 无线 STA 节点数量 |
| arrivalInterval | 0.001 | 数据包到达间隔（秒） |
| payloadSize | 1900 | 数据包大小（字节） |
| cwmin | 15 | 初始退避窗口 |
| cwmax | 1023 | 最大退避窗口 |
| simulationTime | 3 | 仿真时间（秒） |
| dataRate | 54 | 数据发送速率（Mbps） |
| controlRate | 6 | 控制帧发送速率（Mbps） |

## 常见问题

### 1. 编译失败

```bash
# 清理后重新编译
./ns3 clean
./ns3 configure
./ns3 build
```

### 2. 运行脚本权限错误

```bash
# 给运行脚本添加执行权限
chmod +x run_exp1.sh run_exp2.sh
```

### 3. Python 依赖缺失

```bash
# 安装依赖
pip install pandas matplotlib
```

## 作者信息

| 项目 | 内容 |
|:---|:---|
| 姓名 | 何锟塬 |
| 学号 | U202390035 |
| 专业班级 | 种子2301班 |
| 课程 | 无线通信原理 |
```
