import os
import pandas as pd
import numpy as np
from pathlib import Path

# 获取脚本所在目录并计算输入/输出路径
script_dir = Path(__file__).resolve().parent
processed_data_dir = script_dir / "processed_data"
output_dir = script_dir / "ggv_planning_data"

# 创建输出文件夹，如果已存在则不报错
output_dir.mkdir(exist_ok=True)

# 读取v_list.csv
v_list_df = pd.read_csv(processed_data_dir / "v_list.csv")
print(f"读取 v_list.csv，形状：{v_list_df.shape}")

# 读取ax_min.csv
ax_min_df = pd.read_csv(processed_data_dir / "ax_min.csv")
print(f"读取 ax_min.csv，形状：{ax_min_df.shape}")

# 读取ay_max.csv
ay_max_df = pd.read_csv(processed_data_dir / "ay_max.csv")
print(f"读取 ay_max.csv，形状：{ay_max_df.shape}")

# 读取ax_max.csv
ax_max_df = pd.read_csv(processed_data_dir / "ax_max.csv")
print(f"读取 ax_max.csv，形状：{ax_max_df.shape}")

# 读取gg_exponent.csv
gg_exponent_df = pd.read_csv(processed_data_dir / "gg_exponent.csv")
print(f"读取 gg_exponent.csv，形状：{gg_exponent_df.shape}")

# 创建第一个CSV文件: v_list + abs(ax_min) + ay_max
# 取ax_min的绝对值
ax_min_abs = np.abs(ax_min_df.iloc[:, 0])  # 取第一列并计算绝对值

# 创建新的DataFrame
ggv_df = pd.DataFrame({
    'v_mps': v_list_df.iloc[:, 0],           # v_list的第一列
    'ax_max_mps2': ax_min_abs,               # ax_min的绝对值
    'ay1_max_mps2': ay_max_df.iloc[:, 0]     # ay_max的第一列
})

# 保存第一个CSV文件
ggv_output_path = output_dir / "ggv_data.csv"
ggv_df.to_csv(ggv_output_path, index=False)
print(f"已保存 ggv_data.csv 到 {ggv_output_path}，形状：{ggv_df.shape}")

# 创建第二个CSV文件: v_list + ax_max
# 创建新的DataFrame
ax_max_df_new = pd.DataFrame({
    'v_mps': v_list_df.iloc[:, 0],              # v_list的第一列
    'ax_max_machines_mps2': ax_max_df.iloc[:, 0] # ax_max的第一列
})

# 保存第二个CSV文件
ax_max_output_path = output_dir / "ax_max_data.csv"
ax_max_df_new.to_csv(ax_max_output_path, index=False)
print(f"已保存 ax_max_data.csv 到 {ax_max_output_path}，形状：{ax_max_df_new.shape}")

# 创建第三个CSV文件: v_list + abs(ax_min) + ay_max + gg_exponent
# 创建四列的DataFrame
ggv_extended_df = pd.DataFrame({
    'v_mps': v_list_df.iloc[:, 0],              # v_list的第一列
    'ax_max_mps2': ax_min_abs,                  # ax_min的绝对值
    'ay1_max_mps2': ay_max_df.iloc[:, 0],       # ay_max的第一列
    'n': gg_exponent_df.iloc[:, 0]              # gg_exponent的第一列
})

# 保存第三个CSV文件
ggv_extended_output_path = output_dir / "ggv_data.csv"
ggv_extended_df.to_csv(ggv_extended_output_path, index=False)
print(f"已保存 ggv_data.csv 到 {ggv_extended_output_path}，形状：{ggv_extended_df.shape}")

print("处理完成。")