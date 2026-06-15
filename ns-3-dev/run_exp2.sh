#!/bin/bash

# 确保脚本在出错时停止
set -e

echo "开始编译 ns-3..."
./ns3 build

echo "正在运行实验 1: 节点数量扫描 (Nodes)..."
./ns3 run "scratch/ns3_exp2 --mode=nodes"

echo "正在运行实验 2: 流量到达率扫描 (Arrival)..."
./ns3 run "scratch/ns3_exp2 --mode=arrival"

echo "正在运行实验 3: 初始退避窗口扫描 (CWmin)..."
./ns3 run "scratch/ns3_exp2 --mode=cwmin"

echo "正在运行实验 4: 最大退避次数扫描 (CWmax)..."
./ns3 run "scratch/ns3_exp2 --mode=cwmax"

echo "所有实验已完成！结果文件："
ls -l *_results.csv