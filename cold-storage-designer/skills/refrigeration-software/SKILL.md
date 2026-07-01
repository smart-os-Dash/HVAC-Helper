---
name: refrigeration-software
description: 冷库制冷系统设计相关软件操作指南。涵盖 AutoCAD（冷库制图绘图）、天正暖通（暖通CAD插件）、Microsoft Word（计算书排版）、CoolPack（制冷循环分析）、SOLKANE（制冷剂物性查询）。适用于：冷库施工图绘制、系统原理图设计、计算书排版写作、制冷循环性能分析、制冷剂物性参数查询、管道布置图绘制、参考文献管理。
---

# 冷库设计软件操作指南

本技能提供冷库制冷系统设计中常用软件的操作指导。

## 补充专用技能

如需更详细的绘图指导，请配合以下专用技能使用：
- **`$cad-cold-storage`** — AutoCAD 冷库工程绘图（平面图/系统图/管道图/图块制作/出图）
- **`$tianzheng-cold-storage`** — 天正暖通冷库制图（天正命令/冷库平面图/系统图/设备统计/出图）

## 软件清单

| 软件 | 用途 | 参考文件 |
|:---|:---|:---|
| **AutoCAD** | 冷库建筑平面图、系统原理图、管道布置图 | `references/cad/` |
| **天正暖通** | AutoCAD暖通插件：冷库专用绘图工具 | `references/tianzheng/` |
| **Microsoft Word** | 计算书排版：公式/表格/三线表/目录/参考文献 | `references/word/` |
| **CoolPack** | 制冷循环热力分析与压焓图绘制 | `references/coolpack/` |
| **SOLKANE** | 制冷剂物性参数查询与循环计算 | `references/solkane/` |

## 使用场景速查

| 需要做什么 | 用哪个软件 | 技能或参考文件 |
|:---|:---|:---|
| 冷库建筑平面图 | AutoCAD | `$cad-cold-storage` 或 `references/cad/` |
| 制冷系统原理图 | AutoCAD | `$cad-cold-storage` 或 `references/cad/` |
| 天正暖通冷库绘图 | 天正暖通 | `$tianzheng-cold-storage` 或 `references/tianzheng/` |
| 计算书排版 | Word | `references/word/word_冷库计算书排版.md` |
| 公式/三线表/目录 | Word | `references/word/word_冷库计算书排版.md` |
| 制冷循环分析 | CoolPack | `references/coolpack/coolpack_循环分析.md` |
| 制冷剂物性查询 | SOLKANE | `references/solkane/solkane_物性查询.md` |
| 管道布置图 | AutoCAD+天正 | `$cad-cold-storage` + `$tianzheng-cold-storage` |
| 设备明细表 | Excel/天正/Word | `$tianzheng-cold-storage` |

## 参考文件索引

| 文件 | 主要内容 |
|:---|:---|
| `references/word/word_冷库计算书排版.md` | 样式体系/公式编排/三线表/图编号/参考文献/目录/页眉页脚/模板 |
| `references/cad/autocad_冷库制图.md` | 图层/平面图步骤/系统图符号/管道标注/出图比例 |
| `references/tianzheng/tianzheng_暖通设计.md` | 天正命令/冷库图纸清单/技巧 |
| `references/coolpack/coolpack_循环分析.md` | 单级/双级循环/压焓图/管道压降 |
| `references/solkane/solkane_物性查询.md` | 物性查询/制冷剂比较/PipeSizer |