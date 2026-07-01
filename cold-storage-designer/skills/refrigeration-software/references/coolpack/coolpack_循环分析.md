# CoolPack 制冷循环分析

## 一、软件简介

CoolPack 是丹麦技术大学(DTU)开发的免费制冷系统分析软件。
主要用于：
- 单级/双级蒸气压缩制冷循环分析
- 压焓图(lg p-h)绘制
- 系统性能计算 (COP, 制冷量, 功耗)
- 制冷剂物性查询

## 二、典型操作流程

### 1. 单级压缩循环分析

操作步骤：
1. 打开 CoolPack → 选择 "Cycle Analysis" → "Simple Cycle"
2. 选择制冷剂: R717 (Ammonia)
3. 输入参数:
   - 蒸发温度 Te = -10℃
   - 冷凝温度 Tc = 40℃
   - 过冷度 dT_sc = 5℃
   - 过热度 dT_sh = 5℃
   - 等熵效率 eta_is = 0.75
   - 制冷量 Q0 = 86.8 kW (按参考案例)
4. 点击 "Calculate"
5. 读取结果:
   - COP
   - 压缩机功耗
   - 冷凝热负荷
   - 质量流量
   - 排气温度

### 2. 双级压缩循环分析

1. "Cycle Analysis" → "Two-stage Cycle"
2. 选择制冷剂 R717
3. 设置:
   - Te = -30℃ (冻结间)
   - Tc = 40℃
   - 中间冷却方式: 完全中间冷却/不完全中间冷却
4. 计算最优中间压力
5. 读取高/低压级参数

### 3. 压焓图输出

1. "Diagram" → "lg p-h Diagram"
2. 点击 "Draw" 生成压焓图
3. 绘制循环过程:
   - 1→2: 等熵压缩
   - 2→3: 等压冷凝
   - 3→4: 等焓节流
   - 4→1: 等压蒸发
4. 导出为图片用于计算书

## 三、常用功能速查

| 功能 | 菜单位置 | 说明 |
|:---|:---|:---|
| 单级循环 | Cycle Analysis > Simple Cycle | 高温库/中温库 |
| 双级循环 | Cycle Analysis > Two-stage Cycle | 低温库/冻结间 |
| 压焓图 | Diagram > lg p-h Diagram | 输出到计算书 |
| 物性查询 | Ref. Properties > Saturation Table | 查饱和参数 |
| 管道压降 | Pipe sizing > Pressure Drop | 管道设计辅助 |

## 四、课程设计应用

在冷库课程设计中用 CoolPack 可以:
1. 验证手算热力循环结果
2. 生成压焓图插入计算书
3. 快速比较不同蒸发温度/冷凝温度对COP的影响
4. 辅助判断是否需要双级压缩

注意: CoolPack 的数据基于标准物性方程，
与手算查表值可能略有差异，属于正常。
