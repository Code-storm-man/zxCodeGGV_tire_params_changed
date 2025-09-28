import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# 获取脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, 'ggv_planning_data')

# 读取数据文件
ggv_data_path = os.path.join(data_dir, 'ggv_data.csv')
gg_hw_0820_path = os.path.join(data_dir, 'gg_hw_0820.csv')

# 检查文件是否存在
print(f"当前工作目录: {os.getcwd()}")
print(f"脚本目录: {script_dir}")
print(f"数据目录: {data_dir}")

# 读取ggv_data.csv
if os.path.exists(ggv_data_path):
    ggv_df = pd.read_csv(ggv_data_path)
    print("成功读取 ggv_data.csv")
    print(f"ggv_data.csv 列名: {ggv_df.columns.tolist()}")
else:
    print(f"文件不存在: {ggv_data_path}")
    ggv_df = None

# 读取gg_hw_0820.csv (跳过注释行)
if os.path.exists(gg_hw_0820_path):
    gg_hw_df = pd.read_csv(gg_hw_0820_path, comment='#')
    print("成功读取 gg_hw_0820.csv")
    print(f"gg_hw_0820.csv 列名: {gg_hw_df.columns.tolist()}")
else:
    print(f"文件不存在: {gg_hw_0820_path}")
    gg_hw_df = None

# 创建图表
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

# 绘制纵向加速度(ax)随速度(v)的变化
if ggv_df is not None:
    ax1.plot(ggv_df['v_mps'], ggv_df['ax_max_mps2'], marker='o', label='ggv_data', linewidth=2)
    
if gg_hw_df is not None:
    ax1.plot(gg_hw_df.iloc[:, 0], gg_hw_df.iloc[:, 1], marker='s', label='gg_hw_0820', linewidth=2)

ax1.set_xlabel('Velocity (m/s)')
ax1.set_ylabel('Maximum Longitudinal Acceleration (m/s²)')
ax1.set_title('Maximum Longitudinal Acceleration vs Velocity')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 绘制横向加速度(ay)随速度(v)的变化
if ggv_df is not None:
    ax2.plot(ggv_df['v_mps'], ggv_df['ay1_max_mps2'], marker='o', label='ggv_data', linewidth=2)
    
if gg_hw_df is not None:
    ax2.plot(gg_hw_df.iloc[:, 0], gg_hw_df.iloc[:, 2], marker='s', label='gg_hw_0820', linewidth=2)

ax2.set_xlabel('Velocity (m/s)')
ax2.set_ylabel('Maximum Lateral Acceleration (m/s²)')
ax2.set_title('Maximum Lateral Acceleration vs Velocity')
ax2.legend()
ax2.grid(True, alpha=0.3)

# 设置图表样式
plt.tight_layout()

# 保存图表
output_path = os.path.join(script_dir, 'ax_ay_v_comparison.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"图表已保存到: {output_path}")

# 显示图表
plt.show()

# 打印数据摘要
print("\n数据摘要:")
if ggv_df is not None:
    print("ggv_data.csv:")
    print(ggv_df.describe())
    
if gg_hw_df is not None:
    print("\ngg_hw_0820.csv:")
    print(gg_hw_df.describe())