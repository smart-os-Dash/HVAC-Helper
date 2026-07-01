# HVAC 冷库设计 (HVAC Cold Storage Designer)

**Codex 插件** — 专业冷库制冷系统设计工程师技能包

## 简介

本插件为 Codex AI 助手提供了完整的冷库制冷系统设计工程能力，包含从原始资料收集、设计计算、设备选型到施工图绘制的全流程技能。

## 包含的技能

| 技能 | 功能 | 文件数 | 行数 |
|:---|:---|---:|---:|
| **cold-storage-design** | 冷库设计工程计算（核心） | 14 | 2793 |
| **cad-cold-storage** | AutoCAD 冷库制图 | 2 | 199 |
| **tianzheng-cold-storage** | 天正暖通冷库制图 | 2 | 258 |
| **refrigeration-software** | 软件操作总纲（Word/CoolPack/SOLKANE） | 7 | 496 |

### cold-storage-design（核心技能）

12步设计流程：
1. 原始资料收集
2. 冷库规模与容量计算
3. 围护结构设计与 K 值计算
4. 耗冷量 Q1~Q5 逐项计算
5. 冷却设备负荷 Qq 与机械负荷 Qj 汇总
6. 制冷热力循环计算
7. 压缩机选型与校核
8. 冷凝器选型与校核
9. 冷风机选型与校核
10. 辅助设备选型
11. 管道系统设计
12. 施工图纸

参考文件涵盖：
- GB 50072-2021《冷库设计标准》关键条文
- GB 50019-2015 21城市气象参数
- 6本制冷工程教材摘录
- 食品焓值 / 呼吸热 / 保温材料速查表
- 西安500t苹果库完整计算示例（443行）
- 哈尔滨/广州对比案例
- 管道线算图法设计指南
- 冷库地质条件分析

## 安装

### 方式一：直接复制

将 `cold-storage-designer` 文件夹复制到 `~/plugins/` 目录：

```bash
# Linux / macOS
cp -r cold-storage-designer ~/plugins/

# Windows PowerShell
Copy-Item -Path .\cold-storage-designer -Destination $env:USERPROFILE\plugins\ -Recurse
```

### 方式二：通过 Codex 市场

将本插件注册到 Codex 个人市场后，在 Codex 插件页面中点击安装。

## 使用方法

安装后在 Codex 中直接输入设计需求即可自动触发对应技能：

| 需求示例 | 触发的技能 |
|:---|:---|
| "帮我完成冷库课程设计计算书，西安500t苹果库" | cold-storage-design |
| "怎么在AutoCAD中画冷库系统原理图？" | cad-cold-storage |
| "天正暖通怎么布置冷库冷风机？" | tianzheng-cold-storage |
| "帮我算一下外墙K值" | cold-storage-design |
| "选压缩机和冷凝器" | cold-storage-design |
| "Word怎么排三线表？" | refrigeration-software |

## 设计参数默认值

| 参数 | 默认值 |
|:---|:---:|
| 建设地点 | 西安 |
| 冷库规模 | 500 t |
| 储存品种 | 苹果（早熟） |
| 制冷剂 | R717（氨） |
| 供液方式 | 重力供液 |
| 参考规范 | GB 50072-2021 |

## 文件结构

```
cold-storage-designer/
├── .codex-plugin/
│   └── plugin.json              # 插件清单
├── skills/
│   ├── cold-storage-design/
│   │   ├── SKILL.md             # 主技能说明（设计决策树+12步流程+工程判断）
│   │   ├── agents/openai.yaml   # 技能元数据
│   │   ├── references/
│   │   │   ├── design_knowledge_base.md    # 完整设计知识库
│   │   │   ├── standards/gb_standards.md   # GB标准条文+气象数据
│   │   │   ├── books/book_references.md    # 教材摘录+参考文献
│   │   │   ├── data/reference_data.md      # 速查数据表
│   │   │   ├── data/engineering_practice.md # 工程实践指南
│   │   │   ├── calculations/worked_example_xian_full.md  # 完整计算示例
│   │   │   ├── calculations/pipe_sizing_guide.md         # 管道线算图法
│   │   │   ├── cases/design_cases.md        # 对比案例
│   │   │   ├── cases/case_analysis_xian.md  # 实例深度分析
│   │   │   └── templates/calculation_template.md  # 计算书模板
│   │   └── scripts/
│   │       ├── calc_heat_load.py            # 耗冷量计算脚本
│   │       └── calc_refrigeration_cycle.py  # 热力循环计算脚本
│   ├── cad-cold-storage/                    # AutoCAD制图
│   ├── tianzheng-cold-storage/              # 天正暖通制图
│   └── refrigeration-software/              # 软件操作总纲
└── .gitignore
```

## 依赖

- Python 3.8+（用于运行计算脚本）
- Codex 桌面版（用于加载技能）

## 许可

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request 来完善知识库！