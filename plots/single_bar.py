"""
单CSV分组柱状图生成工具
用于从单个CSV文件生成分组柱状图
"""
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import sys
import argparse

# 导入统一风格配置
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE

# 应用统一风格
apply_style()


def plot_grouped_bar_chart(csv_path, output_path=None,
						   title='', xlabel='', ylabel='Value',
						   figsize='single', legend_ncol=3,
						   rotation=0):
	"""
	绘制单CSV分组柱状图

	Parameters:
	-----------
	csv_path : str
		CSV文件路径
	output_path : str
		输出图片路径
	title : str
		图表标题
	xlabel, ylabel : str
		坐标轴标签
	figsize : str or tuple
		图形尺寸
	legend_ncol : int
		图例列数
	rotation : int
		x轴刻度旋转角度
	"""
	df = pd.read_csv(csv_path)

	# 判断第一列是否为类别/规模列
	first_col = df.columns[0]
	if first_col.startswith('Unnamed'):
		x_labels = df.iloc[:, 0].astype(str).tolist()
		y_cols = df.columns[1:].tolist()
	else:
		x_labels = df[first_col].astype(str).tolist()
		y_cols = df.columns[1:].tolist()

	if not y_cols:
		raise ValueError('CSV中没有可绘制的数值列')

	# 自动标题
	if not title:
		title = Path(csv_path).stem

	# 绘图准备
	x = np.arange(len(x_labels))
	n_series = len(y_cols)
	total_width = 0.8
	bar_width = total_width / n_series
	offsets = (np.arange(n_series) - (n_series - 1) / 2) * bar_width

	fig, ax = plt.subplots(figsize=get_figure_size(figsize))

	for i, col in enumerate(y_cols):
		y_values = df[col].tolist()
		ax.bar(x + offsets[i], y_values, bar_width,
			   color=COLOR_PALETTE[i % len(COLOR_PALETTE)],
			   edgecolor='black', linewidth=0.8,
			   label=col)

	ax.set_xticks(x)
	ax.set_xticklabels(x_labels, rotation=rotation, ha='right' if rotation else 'center')

	configure_axes(ax, xlabel=xlabel, ylabel=ylabel, title='')

	# 为标题和图例预留空间
	plt.tight_layout(rect=[0, 0, 1, 0.82])
	if title:
		fig.suptitle(title, fontsize=14, fontweight='bold', y=1.15)

	# 图例放在标题下方（与其他脚本一致的字体大小）
	handles, labels = ax.get_legend_handles_labels()
	if handles:
		legend_cols = min(legend_ncol, len(labels))
		ax.legend(handles, labels,
				  loc='upper center', bbox_to_anchor=(0.5, 1.35),
				  ncol=legend_cols, frameon=True, framealpha=0.9, edgecolor='0.8',
				  fontsize=mpl.rcParams['legend.fontsize'])
		plt.subplots_adjust(top=0.82)

	if output_path:
		plt.savefig(output_path, dpi=300, bbox_inches='tight')
		print(f"图表已保存至: {output_path}")
	else:
		plt.show()

	plt.close()

	return fig, ax


if __name__ == '__main__':
	"""
	运行示例:
	python single_bar.py <csv_path> [output_path] [options]

	示例:
	python single_bar.py data/nvshmem_benchmark/acg_speedup.csv figs/nvshmem_benchmark/acg_speedup.png
	"""

	parser = argparse.ArgumentParser(
		description='从单个CSV文件生成分组柱状图',
		formatter_class=argparse.RawDescriptionHelpFormatter,
		epilog="""
示例:
  python single_bar.py data/nvshmem_benchmark/acg_speedup.csv figs/nvshmem_benchmark/acg_speedup.png
		"""
	)

	# 位置参数
	parser.add_argument('csv', metavar='CSV_FILE',
					   help='CSV文件路径')
	parser.add_argument('output', nargs='?', default=None,
					   help='输出图片路径（可选）')

	# 可选参数
	parser.add_argument('--title', default='speedup vs 1gpu+mpi',
					   help='图表标题')
	parser.add_argument('--xlabel', default='gpus',
					   help='X轴标签')
	parser.add_argument('--ylabel', default='speedup',
					   help='Y轴标签')
	parser.add_argument('--figsize', default='single',
					   choices=['single', 'double', 'full'],
					   help='图形尺寸（默认: single）')
	parser.add_argument('--legend-ncol', type=int, default=3,
					   help='图例列数（默认: 3）')
	parser.add_argument('--rotation', type=int, default=0,
					   help='X轴刻度旋转角度')

	args = parser.parse_args()

	csv_path = Path(args.csv)
	output_path = Path(args.output) if args.output else None

	if not csv_path.exists():
		print(f"错误: 文件不存在: {csv_path}")
		sys.exit(1)

	if output_path:
		output_path.parent.mkdir(parents=True, exist_ok=True)

	try:
		plot_grouped_bar_chart(
			csv_path=csv_path,
			output_path=output_path,
			title=args.title,
			xlabel=args.xlabel,
			ylabel=args.ylabel,
			figsize=args.figsize,
			legend_ncol=args.legend_ncol,
			rotation=args.rotation
		)
		print("✓ 图表生成成功")
	except Exception as e:
		print(f"✗ 错误: {e}")
		sys.exit(1)
