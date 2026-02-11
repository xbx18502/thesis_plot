"""
统一的论文图表风格配置文件
用于确保所有图表的视觉一致性
"""
import matplotlib as mpl
import matplotlib.pyplot as plt
from cycler import cycler

# 论文图表统一风格配置
PAPER_STYLE = {
    # 字体设置
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 10,
    "axes.labelsize": 11,
    "axes.titlesize": 12,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.titlesize": 14,
    
    # 线条设置
    "lines.linewidth": 1.5,
    "lines.markersize": 6,
    "lines.markeredgewidth": 0.8,
    
    # 网格设置
    "axes.grid": True,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
    "grid.linewidth": 0.5,
    
    # 图例设置
    "legend.frameon": True,
    "legend.framealpha": 0.9,
    "legend.edgecolor": "0.8",
    "legend.fancybox": False,
    
    # 坐标轴设置
    "axes.linewidth": 1.0,
    "axes.edgecolor": "0.2",
    "axes.axisbelow": True,
    "axes.spines.top": False,
    "axes.spines.right": False,
    
    # 图形设置
    "figure.dpi": 100,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.1,
    
    # 数学公式
    "mathtext.fontset": "stix",
}

# 统一的颜色方案（适合论文的专业配色）
COLOR_PALETTE = [
    '#1f77b4',  # 蓝色
    '#ff7f0e',  # 橙色
    '#2ca02c',  # 绿色
    '#d62728',  # 红色
    '#9467bd',  # 紫色
    '#8c564b',  # 棕色
    '#e377c2',  # 粉色
    '#7f7f7f',  # 灰色
]

# 统一的线型
LINE_STYLES = ['-', '--', '-.', ':', (0, (3, 1, 1, 1))]

# 统一的标记样式
MARKERS = ['o', 's', '^', 'D', 'v', '<', '>', 'p', '*', 'h']


def apply_style():
    """应用论文统一风格"""
    mpl.rcParams.update(PAPER_STYLE)
    # 设置颜色循环
    mpl.rcParams['axes.prop_cycle'] = cycler(color=COLOR_PALETTE)


def get_figure_size(width='single', height_ratio=0.75):
    """
    获取论文标准图形尺寸
    
    Parameters:
    -----------
    width : str or float
        'single' - 单列图 (3.5英寸)
        'double' - 双列图 (7.2英寸)
        'full' - 全页宽 (7.2英寸)
        或直接指定宽度（英寸）
    height_ratio : float
        高度与宽度的比例，默认0.75
    
    Returns:
    --------
    tuple : (width, height) in inches
    """
    width_dict = {
        'single': 3.5,
        'double': 7.2,
        'full': 7.2
    }
    
    if isinstance(width, str):
        w = width_dict.get(width, 5.0)
    else:
        w = width
    
    h = w * height_ratio
    return (w, h)


def configure_axes(ax, xlabel='', ylabel='', title='', 
                   xlim=None, ylim=None, grid=True,
                   xscale=None, yscale=None):
    """
    统一配置坐标轴
    
    Parameters:
    -----------
    ax : matplotlib.axes.Axes
        坐标轴对象
    xlabel, ylabel : str
        坐标轴标签
    title : str
        子图标题
    xlim, ylim : tuple
        坐标轴范围
    grid : bool
        是否显示网格
    xscale, yscale : str
        坐标轴尺度（如'log'、'linear'）
    """
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    if xlim:
        ax.set_xlim(xlim)
    if ylim:
        ax.set_ylim(ylim)
    if xscale:
        ax.set_xscale(xscale)
    if yscale:
        ax.set_yscale(yscale)
    ax.grid(grid)
    
    return ax


# 自动应用风格
apply_style()
