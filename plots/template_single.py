"""
单体图模板
用于从CSV文件快速生成单个图表
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

# 导入统一风格配置
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE, LINE_STYLES, MARKERS

# 应用统一风格
apply_style()


def plot_single_figure(csv_path, output_path=None, 
                       x_col=None, y_cols=None,
                       xlabel='X Axis', ylabel='Y Axis', title='',
                       legend_labels=None, figsize='single'):
    """
    从CSV生成单体图
    
    Parameters:
    -----------
    csv_path : str
        CSV文件路径
    output_path : str
        输出图片路径，如果为None则显示图形
    x_col : str or int
        X轴数据列名或索引（如果为None，使用行索引）
    y_cols : list or str or int
        Y轴数据列名或索引列表
    xlabel, ylabel : str
        坐标轴标签
    title : str
        图表标题
    legend_labels : list
        图例标签列表
    figsize : str or tuple
        图形尺寸
    """
    # 读取数据
    df = pd.read_csv(csv_path)
    
    # 处理x轴数据
    if x_col is None:
        x_data = df.index
    elif isinstance(x_col, int):
        x_data = df.iloc[:, x_col]
    else:
        x_data = df[x_col]
    
    # 处理y轴数据
    if y_cols is None:
        y_cols = df.columns.tolist()
        if x_col in y_cols:
            y_cols.remove(x_col)
    elif not isinstance(y_cols, list):
        y_cols = [y_cols]
    
    # 创建图形
    fig, ax = plt.subplots(figsize=get_figure_size(figsize))
    
    # 绘制每条曲线
    for i, y_col in enumerate(y_cols):
        if isinstance(y_col, int):
            y_data = df.iloc[:, y_col]
            label = df.columns[y_col] if legend_labels is None else legend_labels[i]
        else:
            y_data = df[y_col]
            label = y_col if legend_labels is None else legend_labels[i]
        
        ax.plot(x_data, y_data, 
               color=COLOR_PALETTE[i % len(COLOR_PALETTE)],
               linestyle=LINE_STYLES[i % len(LINE_STYLES)],
               marker=MARKERS[i % len(MARKERS)],
               markevery=max(1, len(x_data) // 10),  # 每10个点显示一个标记
               label=label)
    
    # 配置坐标轴
    configure_axes(ax, xlabel=xlabel, ylabel=ylabel, title=title)
    
    # 添加图例
    if len(y_cols) > 1 or legend_labels:
        ax.legend(loc='best')
    
    # 保存或显示
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path)
        print(f"图表已保存至: {output_path}")
    else:
        plt.show()
    
    plt.close()
    
    return fig, ax


# 使用示例
if __name__ == '__main__':
    """
    运行示例:
    python template_single.py
    
    或自定义参数:
    python template_single.py data/example.csv figs/output.png
    """
    
    # 示例1: 使用默认参数
    example_csv = Path(__file__).parent.parent / 'data' / 'example_single.csv'
    example_output = Path(__file__).parent.parent / 'figs' / 'single_plot.png'
    
    if len(sys.argv) >= 2:
        example_csv = Path(sys.argv[1])
        example_output = Path(sys.argv[2]) if len(sys.argv) >= 3 else None
    
    if example_csv.exists():
        plot_single_figure(
            csv_path=example_csv,
            output_path=example_output,
            x_col=0,  # 第一列作为X轴
            y_cols=[1, 2],  # 第2、3列作为Y轴
            xlabel='Time (s)',
            ylabel='Value',
            title='Single Plot Example',
            legend_labels=['Series 1', 'Series 2'],
            figsize='single'
        )
    else:
        print(f"示例文件不存在: {example_csv}")
        print("请先创建示例数据或指定CSV文件路径")
