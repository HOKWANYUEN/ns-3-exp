#!/bin/bash

# 定义模型列表
MODELS=("ns3::FriisPropagationLossModel" 
        "ns3::LogDistancePropagationLossModel" 
        "ns3::ThreeGppUmiStreetCanyonPropagationLossModel")

# 循环运行并输出状态
for model in "${MODELS[@]}"
do
    echo "--- 正在运行: $model ---"
    ./ns3 run "scratch/ns3_exp1 --lossModel=$model"
    echo "--- $model 运行结束 ---"
done

echo "所有仿真已完成，CSV数据已生成。"
