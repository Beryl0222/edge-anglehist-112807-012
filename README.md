# 可微方向直方图的圆周聚合与模板准入

角以 turn 为单位，1 是整周。directed 周期 1，axial 周期 0.5。采集值加上 old_zero 是物理方向，查询时以对应版本的零点为原点，模板和查询桶均以该查询坐标系表示。samples 各行为 cell、角、幅度和空间权，幅度和空间权非负。原始角度按相邻桶中心之间的物理距离线性分权，跨整周保留总质量。精确落在桶中心的角度梯度取角度增大方向的单侧值。

axial_buckets 各行为 cell、从零计的旧桶编号和最终聚合质量。桶内支持为 old_spaces.axis 两个相邻边界组成的半开角区间。记录只有桶质量，未知落点可分布于该区间及其相反方向，合计仍为原桶质量。cell_groups 标明两种来源各自覆盖的单元。同一 cell 的原始观测和归档桶分开查模板距离，两种记录可能对应重叠采集，不能直接相加。

templates 每行为一个候选模板在查询桶上的非负质量。template_distance 为归一化桶质量之间的 L1 距离，空总质量不参与推荐。事件 compare 的编号 0、1 分别对应换零点前后的版本，backward 的参数表明请求所指的来源。旧模板比较可按空间 cell 查询。

samples/capture.json 记录离线合成采集的布局、参数和到达顺序。其 tensors 字段列出了可读张量，张量文件按形状保存数值和负载摘要。

运行使用 Python 3.11 和 requirements.txt 锁定的 NumPy。若使用新环境，可先安装依赖。

```sh
python3 -m pip install -r requirements.txt
python3 -m materials
python3 -m unittest discover -s tests -v
```

materials 可读取这些输入，打印张量类型、维度、字节数。测试检查同一批样本的协议约定。
