"""
双子图模板（带大标题）
用于从CSV文件快速生成包含2个子图的组合图表
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

# 导入统一风格配置
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE, LINE_STYLES, MARKERS

# 应用统一风格
apply_style()


def plot_two_subplots(csv_path1, csv_path2=None, output_path=None,
                      main_title='',
                      # 子图1参数
                      x_col1=None, y_cols1=None,
                      xlabel1='X Axis', ylabel1='Y Axis', subtitle1='(a)',
                      legend_labels1=None,
                      # 子图2参数
                      x_col2=None, y_cols2=None,
                      xlabel2='X Axis', ylabel2='Y Axis', subtitle2='(b)',
                      legend_labels2=None,
                      # 布局参数
                      layout='horizontal',  # 'horizontal' 或 'vertical'
                      figsize='double'):
    """
    从CSV生成包含2个子图的组合图表
    
    Parameters:
    -----------
    csv_path1 : str
        第一个CSV文件路径（如果csv_path2为None，则两个子图使用同一文件）
    csv_path2 : str
        第二个CSV文件路径
    output_path : str
        输出图片路径
    main_title : str
        大标题
    x_col1, x_col2 : str or int
        X轴数据列名或索引
    y_cols1, y_cols2 : list
        Y轴数据列名或索引列表
    xlabel1, ylabel1, subtitle1 : str
        子图1的标签和标题
    xlabel2, ylabel2, subtitle2 : str
        子图2的标签和标题
    legend_labels1, legend_labels2 : list
        图例标签列表
    layout : str
        布局方式：'horizontal'（横向1行2列）或 'vertical'（纵向2行1列）
    figsize : str or tuple
        图形尺寸
    """
    # 读取数据
    df1 = pd.read_csv(csv_path1)
    df2 = pd.read_csv(csv_path2) if csv_path2 else df1
    
    # 设置图形布局
    if layout == 'horizontal':
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=get_figure_size(figsize, height_ratio=0.45))
    else:  # vertical
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=get_figure_size(figsize, height_ratio=1.5))
    
    # === 绘制子图1 ===
    _plot_subplot(ax1, df1, x_col1, y_cols1, xlabel1, ylabel1, subtitle1, legend_labels1)
    
    # === 绘制子图2 ===
    _plot_subplot(ax2, df2, x_col2, y_cols2, xlabel2, ylabel2, subtitle2, legend_labels2)
    
    # 调整布局
    plt.tight_layout()
    
    # 设置大标题（在tight_layout之后，以免被覆盖）
    if main_title:
        fig.suptitle(main_title, fontsize=14, fontweight='bold', y=0.99)
        # 为大标题留出空间，降低子图上边界
        plt.subplots_adjust(top=0.8)
    
    # 保存或显示
    if output_path:
        plt.savefig(output_path)
        print(f"图表已保存至: {output_path}")
    else:
        plt.show()
    
    plt.close()
    
    return fig, (ax1, ax2)


def _plot_subplot(ax, df, x_col, y_cols, xlabel, ylabel, title, legend_labels):
    """内部函数：绘制单个子图"""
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
               markevery=max(1, len(x_data) // 10),
               label=label)
    
    # 配置坐标轴
    configure_axes(ax, xlabel=xlabel, ylabel=ylabel, title=title)
    
    # 添加图例
    if len(y_cols) > 1 or legend_labels:
        ax.legend(loc='best')


# 使用示例
if __name__ == '__main__':
    """
    运行示例:
    python template_subplot.py
    
    或自定义参数:
    python template_subplot.py data/example1.csv data/example2.csv figs/output.png
    """
    
    # 示例：使用两个不同的CSV文件
    example_csv1 = Path(__file__).parent.parent / 'data' / 'example_subplot1.csv'
    example_csv2 = Path(__file__).parent.parent / 'data' / 'example_subplot2.csv'
    example_output = Path(__file__).parent.parent / 'figs' / 'subplot.png'
    
    if len(sys.argv) >= 2:
        example_csv1 = Path(sys.argv[1])
        example_csv2 = Path(sys.argv[2]) if len(sys.argv) >= 3 else None
        example_output = Path(sys.argv[3]) if len(sys.argv) >= 4 else None
    
    if example_csv1.exists():
        plot_two_subplots(
            csv_path1=example_csv1,
            csv_path2=example_csv2,
            output_path=example_output,
            main_title='Comparison of Two Datasets',
            # 子图1
            x_col1=0,
            y_cols1=[1, 2],
            xlabel1='Time (s)',
            ylabel1='Temperature (°C)',
            subtitle1='(a) Dataset 1',
            legend_labels1=['Sensor A', 'Sensor B'],
            # 子图2
            x_col2=0,
            y_cols2=[1, 2],
            xlabel2='Time (s)',
            ylabel2='Pressure (Pa)',
            subtitle2='(b) Dataset 2',
            legend_labels2=['Channel 1', 'Channel 2'],
            # 布局
            layout='horizontal',
            figsize='double'
        )
    else:
        print(f"示例文件不存在: {example_csv1}")
        print("请先创建示例数据或指定CSV文件路径")
