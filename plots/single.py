"""
单体图模板
用于从CSV文件快速生成单个图表
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path
import sys
import argparse

# 导入统一风格配置
# sys.path.append(str(Path(__file__).resolve().parent.parent))
from style import apply_style, get_figure_size, configure_axes, COLOR_PALETTE, LINE_STYLES, MARKERS

# 应用统一风格
apply_style()


def plot_single_figure(csv_path, output_path=None, 
                       x_col=None, y_cols=None,
                       xlabel='X Axis', ylabel='Y Axis', title='',
                       legend_labels=None, figsize='single',
                       xscale=None, yscale=None,
                       legend_outside=True, legend_ncol=3,
                       x_scientific=False):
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
    xscale, yscale : str
        坐标轴尺度（如'log'、'linear'）
    legend_outside : bool
        是否将图例放在图外（标题下方）
    legend_ncol : int
        图例的列数
    x_scientific : bool
        X轴是否使用科学计数法（默认: False）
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
    
    # 配置坐标轴（不包含标题，标题将作为大标题放在顶部）
    configure_axes(
        ax,
        xlabel=xlabel,
        ylabel=ylabel,
        title='',
        xscale=xscale,
        yscale=yscale
    )
    
    # 如果使用对数坐标，使用matplotlib的默认对数格式（10^n）
    if xscale == 'log' and x_scientific==False:
        # 使用LogLocator自动选择合适的刻度位置
        from matplotlib.ticker import LogLocator
        ax.xaxis.set_major_locator(LogLocator(base=10.0, numticks=10))
        # 禁用次要刻度标签以避免过于密集
        ax.xaxis.set_minor_formatter(ticker.NullFormatter())
    elif x_scientific and xscale == 'log':
        # 对数坐标下的科学计数法，手动选择刻度避免重叠
        import numpy as np
        # 获取实际数据点
        unique_x = sorted(set(x_data))
        
        # 根据数据点数量决定刻度策略
        if len(unique_x) <= 6:
            # 数据点较少，直接使用所有数据点作为刻度
            tick_positions = unique_x
        else:
            # 数据点较多，选择合适的间隔
            step = max(1, len(unique_x) // 6)
            tick_positions = unique_x[::step]
            # 确保包含最后一个点
            if unique_x[-1] not in tick_positions:
                tick_positions = list(tick_positions) + [unique_x[-1]]
        
        ax.set_xticks(tick_positions)
        # 使用科学计数法格式化
        ax.xaxis.set_major_formatter(ticker.ScalarFormatter(useMathText=True))
        ax.ticklabel_format(style='sci', axis='x', scilimits=(0, 0))
        ax.xaxis.set_minor_formatter(ticker.NullFormatter())
    elif x_scientific:
        # 非对数坐标下的科学计数法
        ax.xaxis.set_major_formatter(ticker.ScalarFormatter(useMathText=True))
        ax.ticklabel_format(style='sci', axis='x', scilimits=(0, 0))
    
    # 处理y轴刻度，避免只显示第一个点附近的刻度
    if yscale == 'log':
        # 对数坐标下，获取所有y数据点
        all_y_data = []
        for y_col in y_cols:
            if isinstance(y_col, int):
                y_data = df.iloc[:, y_col]
            else:
                y_data = df[y_col]
            all_y_data.extend(y_data.dropna().tolist())
        
        if all_y_data:
            import numpy as np
            unique_y = sorted(set(all_y_data))
            
            # 如果数据点很接近，进行过滤以避免标签重叠
            # 使用对数空间来判断点的接近程度
            if len(unique_y) > 1:
                log_y = [np.log10(y) for y in unique_y]
                total_log_range = log_y[-1] - log_y[0]
                min_log_distance = max(total_log_range / 5, 0.15)  # 最多5个刻度，且最小间隔0.15
                
                filtered_y = [unique_y[0]]  # 始终包含第一个点
                for i in range(1, len(unique_y) - 1):
                    # 检查与已选刻度的对数距离
                    if all(abs(log_y[i] - np.log10(tick)) >= min_log_distance for tick in filtered_y):
                        filtered_y.append(unique_y[i])
                
                # 添加最后一个点前，检查是否与倒数第二个已选刻度太接近
                if len(filtered_y) > 0 and abs(log_y[-1] - np.log10(filtered_y[-1])) < min_log_distance:
                    # 如果最后一个点与倒数第二个刻度太接近，移除倒数第二个
                    if len(filtered_y) > 1:
                        filtered_y.pop()
                filtered_y.append(unique_y[-1])  # 添加最后一个点
                
                tick_positions_y = filtered_y
            else:
                tick_positions_y = unique_y
            
            # 强制设置刻度位置
            ax.set_yticks(tick_positions_y)
            # 格式化y轴标签
            ax.yaxis.set_major_formatter(ticker.ScalarFormatter())
            ax.yaxis.get_major_formatter().set_scientific(False)
            ax.yaxis.set_minor_formatter(ticker.NullFormatter())
    
    # 先调整布局为图例和标题预留空间
    plt.tight_layout(rect=[0, 0, 1, 0.85])
    
    # 设置标题在最顶部
    if title:
        fig.suptitle(title, fontsize=14, fontweight='bold', y=1.2)
    
    # 图例放在标题下方（图外），避免遮挡
    if legend_outside and (len(y_cols) > 1 or legend_labels):
        handles, labels = ax.get_legend_handles_labels()
        if handles:
            # 图例放在标题下方
            fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 1.05),
                       ncol=legend_ncol, frameon=False)
            # 为标题和图例预留空间
            plt.subplots_adjust(top=0.85)
    elif len(y_cols) > 1 or legend_labels:
        # 如果不使用外部图例，则使用传统方式
        ax.legend(loc='best')
    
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
    python single.py data/example.csv [output.png] [options]
    
    示例:
    python single.py data/example_single.csv figs/output.png
    python single.py data/example_single.csv figs/output.png --x-scientific
    """
    
    parser = argparse.ArgumentParser(
        description='从CSV文件生成单体曲线图',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python single.py data/example.csv figs/output.png
  python single.py data/example.csv figs/output.png --x-scientific
        """
    )
    
    parser.add_argument('csv', nargs='?', 
                        default=str(Path(__file__).parent.parent / 'data' / 'example_single.csv'),
                        help='CSV文件路径')
    parser.add_argument('output', nargs='?', default=None,
                        help='输出图片路径（可选）')
    parser.add_argument('--x-scientific', action='store_true', default=False,
                        help='X轴使用科学计数法')
    
    args = parser.parse_args()
    
    example_csv = Path(args.csv)
    example_output = Path(args.output) if args.output else None
    
    if example_csv.exists():
        plot_single_figure(
            csv_path=example_csv,
            output_path=example_output,
            x_col=0,  # 第一列作为X轴
            y_cols=[1, 2],  # 第2、3、4列作为Y轴
            xlabel='gpus',
            ylabel='time (s)',
            title='elapsed time vs number of gpus \n using mpi',
            legend_labels=['acg','acg-pipelined'],
            figsize='single',
            xscale='log',
            yscale='log',
            x_scientific=True
        )
    else:
        print(f"示例文件不存在: {example_csv}")
        print("请先创建示例数据或指定CSV文件路径")
