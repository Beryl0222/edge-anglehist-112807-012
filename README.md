# 可微方向直方图的圆周聚合与模板准入

角以 turn 为单位，1 是整周。directed 周期 1，axial 周期 0.5。event rows 使用 cell、角、幅度和空间权，幅度非负。原始角度按两个相邻桶中心的相对距离线性分配，转过整周不损失质量。agg 的桶按边隔开的半开整数顺序，记录整个桶内未知位置的总幅度。一份记录的极性转换可能在两个相反角度上分割总质量，不允许复制。template_distance 为归一化桶质量之间的 L1 距离，空总质量不参与推荐。 原始角在非等宽桶之间以相邻中心的物理距离分权，精确落在桶中心的角度梯度取较大方向的单侧值。  templates 行是两个候选模板，输出比较允许按空间 cell 选择。aggregate 的同一组桶按共享 cell 提供，不假设精确子桶定位。

samples/capture.json 记录离线合成采集的布局、参数和到达顺序。其 tensors 字段列出了可读张量，张量文件按形状保存数值和负载摘要。

运行使用 Python 3.11 和 requirements.txt 锁定的 NumPy。若使用新环境，可先安装依赖。

```sh
python3 -m pip install -r requirements.txt
python3 -m materials
python3 -m unittest discover -s tests -v
```

materials 可读取这些输入，打印张量类型、维度、字节数。测试检查同一批样本的协议约定。
