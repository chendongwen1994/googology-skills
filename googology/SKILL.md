---
name: googology
description: 大数理论（Googology）知识库 - 桌面精简版大数理论文档的导航与按需查阅。涵盖 Knuth 箭头、Graham 数、Veblen 函数、序数折叠函数 OCF（Bachmann/Madore/Buchholz/Rathjen/Stegert/Arai 等）、Bashicu 矩阵、Y 序列、证明论序数、大基数、Goodstein/Hydra/TREE/SCG/Loader、忙碌海狸 BB、Rayo 函数等。当用户询问任何大数 / 序数记号 / 增长率 / 不可计算函数 / 不可定义数 / 证明论强度 / 大基数 时使用。
---

# 大数理论（Googology）知识库 Skill

本 skill 索引位于桌面的精简版大数理论文档库，便于按需查阅。

## 知识库根目录

`C:\Users\dongwenchen\.claude\skills\googology\knowledge_base\`

结构：

```
knowledge_base/
├── README.md           顶层导航
├── 索引.md             两种视图（按章节 / 按增长率渐进披露）
├── 精简知识库/         8 个部分共 31 个 md，论述主线
│   ├── 第一部分_大数入门/
│   ├── 第二部分_经典序数记号/
│   ├── 第三部分_非递归分析/
│   ├── 第四部分_Worm型记号/
│   ├── 第五部分_证明论与集合论/
│   ├── 第六部分_数学问题中的大数/
│   ├── 第七部分_非递归大数/
│   └── 第八部分_大数数学专题/
└── 展开例子库/         105 个独立例子文件
```

## 使用流程

**优先按需读取，不要一次性加载整个库**：

1. **判断主题档位**：先打开 `索引.md`，按"按增长率从小到大"或"按章节"定位相关文件。
2. **读精简知识库**：理解定义、定理、记号递归规则、强度对应。
3. **读展开例子**：查看低值表、展开计算、与 OCF 对照。
4. **必要时回溯原文**：源文档在 `C:\Users\dongwenchen\Desktop\大数理论\`（PDF 解析原版，未删除），仅在精简版不足时查阅。

## 增长率档位速查（用于定位）

| 档位 | 代表 | 例子目录关键词 |
| --- | --- | --- |
| A. < $\omega$ | 古代/物理/数学大数 | 古代大数、物理大数、数学大数 |
| B. $\omega \sim \omega^\omega$ | Ackermann、Knuth、Graham、Conway | Knuth上箭头、Graham数、Conway链、Ackermann、BEAF、SAN、HyperE |
| C. $\varepsilon_0$ (PA) | Goodstein、Hydra、Worm、PH | Goodstein_序列、Hydra_游戏、Beklemishev_Worm、Paris-Harrington |
| D. Veblen 层级 | $\Gamma_0$、SVO、LVO | Veblen函数_二元/多元/序元扩展、弱Veblen |
| E. 经典 OCF (BHO/BO/EBO) | Bachmann/Madore/Buchholz ψ、TREE、SCG | Bachmann_ψ、Madore_ψ、Buchholz_ψ、TREE_函数、SCG、Friedman_树、Buchholz_Hydra |
| F. 高阶 OCF (不可达/Mahlo/弱紧致) | BMS、Y 序列、Rathjen、Stegert | Bashicu矩阵_BM*、Y序列、Jäger_*、Setzer_*、Rathjen_*、Stegert_ψ、Duchhardt |
| G. 稳定/投影/Π_ω | Arai 序数图族、稳定折叠 | Arai_*、Takeuti_序数图、稳定折叠记号、投影折叠记号、强非递归序数、Loader |
| H. 大基数 | 不可达 → Berkeley | 大基数_* |
| I. 不可计算 | BB、ITTM、Friedman 不可计算 | 忙碌海狸_BB、BB_lambda、高阶BB_与_Xi函数、无限时间Turing机_ITTM、Friedman不可计算函数 |
| J. 不可定义 | Rayo、LNG、DaVinci、BIG FOOT | Rayo_函数、大数花园数_LNG、DaVinci_数、BIG_FOOT、Little_Bigeddon_Sasquatch、山脉记号 |

## 回答原则

- **优先用例子文件回答具体问题**（"X 是多大""X 怎么展开"），用精简知识库回答原理性问题（"OCF 怎么构造""Veblen 不动点是什么"）。
- 引用文件用 markdown 链接，绝对路径，例如 [Buchholz_ψ_例子.md](C:/Users/dongwenchen/Desktop/大数理论_精简版/展开例子库/Buchholz_ψ_例子.md)。
- LaTeX 公式用 `$...$` 行内 / `$$...$$` 块状。
- 涉及强度对应、序数节点时，明确给出对应的 FGH/SGH 节点或 OCF 表达式。
- 原始 PDF 解析的源库在 `C:\Users\dongwenchen\Desktop\大数理论\`，仅当精简版信息不足时查阅。
