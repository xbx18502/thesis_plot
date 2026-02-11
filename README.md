# 论文作图项目

## 项目结构

```
plot/
├── data/                          # 存放CSV数据文件
│   ├── example_single.csv         # 单体图示例数据
│   ├── example_subplot1.csv       # 子图1示例数据
│   └── example_subplot2.csv       # 子图2示例数据
├── figs/                          # 保存生成的图片
├── plots/                         # 绘图脚本目录
│   ├── style.py                   # 统一风格配置（核心）
│   ├── template_single.py         # 单体图模板
│   └── template_subplot.py        # 双子图模板
└── README.md                      # 项目说明文档
```

## 快速开始

### 1. 安装依赖

```bash
source venv/bin/activate  # 激活虚拟环境
pip install matplotlib pandas
```

### 2. 生成单体图

```bash
cd plots
python template_single.py ../data/example_single.csv ../figs/single_plot.png
```

或在Python脚本中使用：

```python
from plots.template_single import plot_single_figure

plot_single_figure(
    csv_path='data/my_data.csv',
    output_path='figs/my_plot.png',
    x_col='Time',
    y_cols=['Value1', 'Value2'],
    xlabel='时间 (s)',
    ylabel='数值',
    title='实验结果',
    legend_labels=['实验组', '对照组'],
    figsize='single'  # 或 'double'
)
```

### 3. 生成双子图（带大标题）

```bash
cd plots
python template_subplot.py ../data/example_subplot1.csv ../data/example_subplot2.csv ../figs/subplot.png
```

```bash
python plots/subplot_share_legend.py data/nvshmem_benchmark/mpi_nvshmem_put_bw_1node.csv data/nvshmem_benchmark/mpi_nvshmem_put_bw_2node.csv figs/nvshmem_benchmark/mpi_nvshmem_put_bw.png
```

或在Python脚本中使用：

```python
from plots.template_subplot import plot_two_subplots

plot_two_subplots(
    csv_path1='data/dataset1.csv',
    csv_path2='data/dataset2.csv',
    output_path='figs/comparison.png',
    main_title='实验结果对比分析',
    # 子图1配置
    x_col1='Time',
    y_cols1=['Temp1', 'Temp2'],
    xlabel1='时间 (s)',
    ylabel1='温度 (°C)',
    subtitle1='(a) 温度变化',
    legend_labels1=['传感器A', '传感器B'],
    # 子图2配置
    x_col2='Time',
    y_cols2=['Press1', 'Press2'],
    xlabel2='时间 (s)',
    ylabel2='压力 (Pa)',
    subtitle2='(b) 压力变化',
    legend_labels2=['通道1', '通道2'],
    layout='horizontal',  # 'horizontal' 或 'vertical'
    figsize='double'
)
```

## 统一风格配置

所有图表自动应用以下统一风格（在 `plots/style.py` 中配置）：

### 字体
- 字体族: Times New Roman (serif)
- 主字体大小: 10pt
- 标题字体: 12-14pt

### 线条
- 线宽: 1.5
- 标记大小: 6
- 统一的颜色方案（8种专业配色）
- 5种线型: 实线、虚线、点划线等

### 图形输出
- 显示DPI: 100
- 保存DPI: 300（适合论文发表）
- 自动裁剪边距

### 坐标轴
- 移除上边框和右边框
- 统一网格样式
- 刻度标签大小: 9pt

## 自定义风格

如需修改全局风格，编辑 `plots/style.py` 中的 `PAPER_STYLE` 字典：

```python
PAPER_STYLE = {
    "font.size": 10,        # 修改字体大小
    "lines.linewidth": 2.0,  # 修改线宽
    # ... 其他配置
}
```

## CSV文件格式要求

### 基本格式
```csv
Time,Value1,Value2,Value3
0,1.2,3.4,5.6
1,2.3,4.5,6.7
2,3.4,5.6,7.8
```

- 第一行为列名
- 第一列通常为X轴数据（时间、位置等）
- 其余列为Y轴数据

## 批量生成图表

创建自己的脚本，例如 `plots/batch_plot.py`:

```python
from template_single import plot_single_figure
from pathlib import Path

# 定义多个图表配置
configs = [
    {
        'csv_path': 'data/exp1.csv',
        'output_path': 'figs/exp1.png',
        'title': '实验1结果',
        'ylabel': '温度 (°C)'
    },
    {
        'csv_path': 'data/exp2.csv',
        'output_path': 'figs/exp2.png',
        'title': '实验2结果',
        'ylabel': '压力 (Pa)'
    },
]

# 批量生成
for config in configs:
    plot_single_figure(**config)
```

## 高级功能

### 修改图形尺寸
- `'single'`: 3.5英寸（单列图）
- `'double'`: 7.2英寸（双列图）
- 自定义: `figsize=(6, 4)` 或 `figsize=6`

### 子图布局
- `layout='horizontal'`: 横向排列（1行2列）
- `layout='vertical'`: 纵向排列（2行1列）

### 数据列指定方式
- 按列名: `x_col='Time'`, `y_cols=['Temp', 'Press']`
- 按索引: `x_col=0`, `y_cols=[1, 2]`
- 自动模式: `x_col=None` (使用行索引), `y_cols=None` (使用所有列)

## 注意事项

1. **分辨率**: 保存的图片为300 DPI，适合论文发表
2. **字体**: 使用Times New Roman，符合大多数期刊要求
3. **颜色**: 8色配色方案，足够区分多条曲线
4. **格式**: 默认保存为PNG，可修改为PDF或其他格式

## 扩展模板

如需创建3个或更多子图，可参考 `template_subplot.py` 进行扩展：

```python
fig, axes = plt.subplots(2, 2, figsize=get_figure_size('double', 1.0))
# 绘制4个子图...
```

## 问题排查

- 如果中文显示异常，请在 `style.py` 中添加中文字体配置
- 如果线条太细/粗，调整 `PAPER_STYLE['lines.linewidth']`
- 如果图例重叠，使用 `ax.legend(loc='upper right')` 指定位置
