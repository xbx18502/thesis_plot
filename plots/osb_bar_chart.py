"""
双子图柱状图生成工具
用于绘制两个CSV文件的对比双子图柱状图
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import sys
import argparse

# 导入统一风格配置
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE

# 应用统一风格
apply_style()


def plot_bar_chart(csv_path1, csv_path2, output_path=None,
                   main_title='Comparison',
                   subtitle1='(a) Condition 1',
                   subtitle2='(b) Condition 2',
                   ylabel='Value',
                   figsize='double',
                   legend_ncol=2):
    """
    绘制对比柱状图
    
    Parameters:
    -----------
    csv_path1 : str
        第一个CSV文件路径
    csv_path2 : str
        第二个CSV文件路径
    output_path : str
        输出图片路径
    main_title : str
        大标题
    subtitle1, subtitle2 : str
        子图标题
    ylabel : str
        Y轴标签
    figsize : str or tuple
        图形尺寸
    legend_ncol : int
        图例列数
    """
    # 读取数据
    df1 = pd.read_csv(csv_path1)
    df2 = pd.read_csv(csv_path2)
    
    # 设置图形布局（横向1行2列）
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=get_figure_size(figsize, height_ratio=0.45))
    
    # 获取类别和数值
    categories = df1.columns.tolist()
    values1 = df1.iloc[0].tolist()
    values2 = df2.iloc[0].tolist()
    
    # 设置柱状图参数
    x = np.arange(len(categories))
    width = 0.6
    
    # === 绘制子图1 (1 Node) ===
    bars1 = ax1.bar(x, values1, width, 
                    color=[COLOR_PALETTE[i] for i in range(len(categories))],
                    edgecolor='black', linewidth=0.8)
    
    # 配置子图1
    ax1.set_xlabel('')
    ax1.set_ylabel(ylabel)
    ax1.set_title(subtitle1, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, rotation=15, ha='right')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # 在柱子上方显示数值
    for bar, value in zip(bars1, values1):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.6f}',
                ha='center', va='bottom', fontsize=8)
    
    # === 绘制子图2 (2 Nodes) ===
    bars2 = ax2.bar(x, values2, width,
                    color=[COLOR_PALETTE[i] for i in range(len(categories))],
                    edgecolor='black', linewidth=0.8)
    
    # 配置子图2
    ax2.set_xlabel('')
    ax2.set_ylabel(ylabel)
    ax2.set_title(subtitle2, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(categories, rotation=15, ha='right')
    ax2.grid(True, axis='y', alpha=0.3)
    
    # 在柱子上方显示数值
    for bar, value in zip(bars2, values2):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.6f}',
                ha='center', va='bottom', fontsize=8)
    
    # 先调整布局为图例和大标题预留空间
    plt.tight_layout(rect=[0, 0, 1, 0.85])
    
    # 设置大标题在最顶部
    if main_title:
        fig.suptitle(main_title, fontsize=14, fontweight='bold', y=1.2)
    
    # 创建共享图例（在大标题下方，图外）
    # 从bars1提取图例句柄和标签
    handles = [bars1[i] for i in range(len(categories))]
    labels = categories
    
    # 图例放在大标题下方，图的上方
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 1.05),
               ncol=legend_ncol, frameon=True, framealpha=0.9, edgecolor='0.8')
    
    # 调整子图位置，为大标题和图例预留空间
    plt.subplots_adjust(top=0.85)
    
    # 保存或显示
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"图表已保存至: {output_path}")
    else:
        plt.show()
    
    plt.close()
    
    return fig, (ax1, ax2)


# 使用示例
if __name__ == '__main__':
    """
    运行示例:
    python osb_bar_chart.py <csv_path1> <csv_path2> [output_path] [options]
    
    示例1 - 基本使用:
    python osb_bar_chart.py data/osb_1node.csv data/osb_2node.csv figs/output.png
    
    示例2 - 带标题和标签:
    python osb_bar_chart.py data/file1.csv data/file2.csv figs/output.png \\
        --main-title "Performance Comparison" \\
        --subtitle1 "(a) Scenario 1" \\
        --subtitle2 "(b) Scenario 2" \\
        --ylabel "Throughput (MB/s)"
    """
    
    parser = argparse.ArgumentParser(
        description='从两个CSV文件生成对比柱状图',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 基本用法
  python osb_bar_chart.py data/osb_1node.csv data/osb_2node.csv

  # 自定义参数
  python osb_bar_chart.py data/file1.csv data/file2.csv figs/output.png \\
    --main-title "性能对比" \\
    --subtitle1 "(a) 1节点" \\
    --subtitle2 "(b) 2节点" \\
    --ylabel "延迟 (us)"
        """
    )
    
    # 位置参数
    parser.add_argument('csv1', metavar='CSV_FILE_1',
                       help='第一个CSV文件路径')
    parser.add_argument('csv2', metavar='CSV_FILE_2',
                       help='第二个CSV文件路径')
    parser.add_argument('output', nargs='?', default=None,
                       help='输出图片路径（可选）')
    
    # 可选参数
    parser.add_argument('--main-title', default='Billion(10^9) Updates/PE \n per second [GUP/s]',
                       help='大标题（默认: Comparison）')
    parser.add_argument('--subtitle1', default='1 node',
                       help='第一个子图标题（默认: (a) Condition 1）')
    parser.add_argument('--subtitle2', default='2 nodes',
                       help='第二个子图标题（默认: (b) Condition 2）')
    parser.add_argument('--ylabel', default=' [GUP/s]',
                       help='Y轴标签（默认: Value）')
    parser.add_argument('--figsize', default='double',
                       choices=['single', 'double', 'full'],
                       help='图形尺寸（默认: double）')
    parser.add_argument('--legend-ncol', type=int, default=2,
                       help='图例列数（默认: 2）')
    
    args = parser.parse_args()
    
    # 转换路径对象
    csv_path1 = Path(args.csv1)
    csv_path2 = Path(args.csv2)
    output_path = Path(args.output) if args.output else None
    
    # 检查文件是否存在
    if not csv_path1.exists():
        print(f"错误: 文件不存在: {csv_path1}")
        sys.exit(1)
    
    if not csv_path2.exists():
        print(f"错误: 文件不存在: {csv_path2}")
        sys.exit(1)
    
    # 自动创建输出目录
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 生成图表
    try:
        plot_bar_chart(
            csv_path1=csv_path1,
            csv_path2=csv_path2,
            output_path=output_path,
            main_title=args.main_title,
            subtitle1=args.subtitle1,
            subtitle2=args.subtitle2,
            ylabel=args.ylabel,
            figsize=args.figsize,
            legend_ncol=args.legend_ncol
        )
        print("✓ 图表生成成功")
    except Exception as e:
        print(f"✗ 错误: {e}")
        sys.exit(1)
"""
柱状图生成工具
支持单CSV分组柱状图与双CSV对比双子图
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import sys
import argparse

# 导入统一风格配置
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE

# 应用统一风格
apply_style()


def plot_bar_chart(csv_path1, csv_path2, output_path=None,
                   main_title='Comparison',
                   subtitle1='(a) Condition 1',
                   subtitle2='(b) Condition 2',
                   ylabel='Value',
                   figsize='double',
                   legend_ncol=2):
    """
    绘制对比柱状图
    
    Parameters:
    -----------
    csv_path1 : str
        第一个CSV文件路径
    csv_path2 : str
        第二个CSV文件路径
    output_path : str
        输出图片路径
    main_title : str
        大标题
    subtitle1, subtitle2 : str
        子图标题
    ylabel : str
        Y轴标签
    figsize : str or tuple
        图形尺寸
    legend_ncol : int
        图例列数
    """
    # 读取数据
    df1 = pd.read_csv(csv_path1)
    df2 = pd.read_csv(csv_path2)
    
    # 设置图形布局（横向1行2列）
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=get_figure_size(figsize, height_ratio=0.45))
    
    # 获取类别和数值
    categories = df1.columns.tolist()
    values1 = df1.iloc[0].tolist()
    values2 = df2.iloc[0].tolist()
    
    # 设置柱状图参数
    x = np.arange(len(categories))
    width = 0.6
    
    # === 绘制子图1 (1 Node) ===
    bars1 = ax1.bar(x, values1, width, 
                    color=[COLOR_PALETTE[i] for i in range(len(categories))],
                    edgecolor='black', linewidth=0.8)
    
    # 配置子图1
    ax1.set_xlabel('')
    ax1.set_ylabel(ylabel)
    ax1.set_title(subtitle1, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, rotation=15, ha='right')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # 在柱子上方显示数值
    for bar, value in zip(bars1, values1):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.6f}',
                ha='center', va='bottom', fontsize=8)
    
    # === 绘制子图2 (2 Nodes) ===
    bars2 = ax2.bar(x, values2, width,
                    color=[COLOR_PALETTE[i] for i in range(len(categories))],
                    edgecolor='black', linewidth=0.8)
    
    # 配置子图2
    ax2.set_xlabel('')
    ax2.set_ylabel(ylabel)
    ax2.set_title(subtitle2, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(categories, rotation=15, ha='right')
    ax2.grid(True, axis='y', alpha=0.3)
    
    # 在柱子上方显示数值
    for bar, value in zip(bars2, values2):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:.6f}',
                ha='center', va='bottom', fontsize=8)
    
    # 先调整布局为图例和大标题预留空间
    plt.tight_layout(rect=[0, 0, 1, 0.85])
    
    # 设置大标题在最顶部
    if main_title:
        fig.suptitle(main_title, fontsize=14, fontweight='bold', y=1.2)
    
    # 创建共享图例（在大标题下方，图外）
    # 从bars1提取图例句柄和标签
    handles = [bars1[i] for i in range(len(categories))]
    labels = categories
    
    # 图例放在大标题下方，图的上方
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 1.05),
               ncol=legend_ncol, frameon=True, framealpha=0.9, edgecolor='0.8')
    
    # 调整子图位置，为大标题和图例预留空间
    plt.subplots_adjust(top=0.85)
    
    # 保存或显示
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"图表已保存至: {output_path}")
    else:
        plt.show()
    
    plt.close()
    
    return fig, (ax1, ax2)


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

    # 绘图准备
    x = np.arange(len(x_labels))
    n_series = len(y_cols)
    total_width = 0.8
    bar_width = total_width / n_series
    offsets = (np.arange(n_series) - (n_series - 1) / 2) * bar_width

    fig, ax = plt.subplots(figsize=get_figure_size(figsize))

    handles = []
    for i, col in enumerate(y_cols):
        y_values = df[col].tolist()
        bars = ax.bar(x + offsets[i], y_values, bar_width,
                      color=COLOR_PALETTE[i % len(COLOR_PALETTE)],
                      edgecolor='black', linewidth=0.8,
                      label=col)
        handles.append(bars)

    ax.set_xticks(x)
    ax.set_xticklabels(x_labels, rotation=rotation, ha='right' if rotation else 'center')

    configure_axes(ax, xlabel=xlabel, ylabel=ylabel, title='')

    # 为标题和图例预留空间
    plt.tight_layout(rect=[0, 0, 1, 0.85])
    if title:
        fig.suptitle(title, fontsize=14, fontweight='bold', y=1.2)

    # 图例放在标题下方
    fig.legend(loc='upper center', bbox_to_anchor=(0.5, 1.05),
               ncol=legend_ncol, frameon=True, framealpha=0.9, edgecolor='0.8')
    plt.subplots_adjust(top=0.85)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"图表已保存至: {output_path}")
    else:
        plt.show()

    plt.close()

    return fig, ax


# 使用示例
if __name__ == '__main__':
    """
    运行示例:
    python osb_bar_chart.py <csv_path> [output_path]
    python osb_bar_chart.py <csv_path1> <csv_path2> [output_path] [options]
    
    示例1 - 单CSV分组柱状图:
    python osb_bar_chart.py data/nvshmem_benchmark/acg_speedup.csv figs/acg_speedup.png
    
    示例2 - 双CSV对比双子图:
    python osb_bar_chart.py data/osb_1node.csv data/osb_2node.csv figs/output.png
    """
    
    parser = argparse.ArgumentParser(
            description='从单个或两个CSV文件生成柱状图',
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog="""
示例:
    # 单CSV分组柱状图
    python osb_bar_chart.py data/nvshmem_benchmark/acg_speedup.csv figs/acg_speedup.png

    # 双CSV对比柱状图
    python osb_bar_chart.py data/osb_1node.csv data/osb_2node.csv figs/output.png \\
        --main-title "性能对比" \\
        --subtitle1 "(a) 1节点" \\
        --subtitle2 "(b) 2节点" \\
        --ylabel "延迟 (us)"
        """
    )
    
    # 位置参数
    parser.add_argument('csv1', metavar='CSV_FILE_1',
                                             help='第一个CSV文件路径')
    parser.add_argument('csv2_or_output', nargs='?', default=None,
                                             help='第二个CSV文件路径或输出图片路径（可选）')
    parser.add_argument('output', nargs='?', default=None,
                                             help='输出图片路径（可选）')
    
    # 可选参数
    parser.add_argument('--main-title', default='Billion(10^9) Updates/PE \n per second [GUP/s]',
                       help='大标题（默认: Comparison）')
    parser.add_argument('--subtitle1', default='1 node',
                       help='第一个子图标题（默认: (a) Condition 1）')
    parser.add_argument('--subtitle2', default='2 nodes',
                       help='第二个子图标题（默认: (b) Condition 2）')
    parser.add_argument('--ylabel', default=' [GUP/s]',
                       help='Y轴标签（默认: Value）')
    parser.add_argument('--figsize', default='double',
                       choices=['single', 'double', 'full'],
                       help='图形尺寸（默认: double）')
    parser.add_argument('--legend-ncol', type=int, default=2,
                       help='图例列数（默认: 2）')
    parser.add_argument('--title', default='',
                       help='单CSV图表标题')
    parser.add_argument('--xlabel', default='',
                       help='单CSV图表X轴标签')
    parser.add_argument('--rotation', type=int, default=0,
                       help='单CSV图表X轴刻度旋转角度')
    
    args = parser.parse_args()
    
    # 转换路径对象
    csv_path1 = Path(args.csv1)
    csv_path2 = None
    output_path = None

    # 判断单CSV还是双CSV模式
    if args.output:
        csv_path2 = Path(args.csv2_or_output)
        output_path = Path(args.output)
    else:
        if args.csv2_or_output and str(args.csv2_or_output).lower().endswith('.csv'):
            csv_path2 = Path(args.csv2_or_output)
            output_path = None
        else:
            csv_path2 = None
            output_path = Path(args.csv2_or_output) if args.csv2_or_output else None

    # 检查文件是否存在
    if not csv_path1.exists():
        print(f"错误: 文件不存在: {csv_path1}")
        sys.exit(1)

    if csv_path2 and not csv_path2.exists():
        print(f"错误: 文件不存在: {csv_path2}")
        sys.exit(1)

    # 自动创建输出目录
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)

    # 生成图表
    try:
        if csv_path2:
            plot_bar_chart(
                csv_path1=csv_path1,
                csv_path2=csv_path2,
                output_path=output_path,
                main_title=args.main_title,
                subtitle1=args.subtitle1,
                subtitle2=args.subtitle2,
                ylabel=args.ylabel,
                figsize=args.figsize,
                legend_ncol=args.legend_ncol
            )
        else:
            plot_grouped_bar_chart(
                csv_path=csv_path1,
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
