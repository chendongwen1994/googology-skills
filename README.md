# Googology Skills

Claude Code 的两个大数理论（Googology）相关 skills，包含数学知识库与小说创作素材。

## 内容

### [googology/](googology/)

大数理论知识库 skill。涵盖：

- Knuth 箭头、Conway 链、Graham 数
- Veblen 函数、序数折叠函数 OCF（Bachmann / Madore / Buchholz / Rathjen / Stegert / Arai）
- Bashicu 矩阵、Y 序列
- 证明论序数、大基数
- Goodstein / Hydra / TREE / SCG / Loader
- 忙碌海狸 BB、Rayo 函数

知识库按章节与增长率两种视图组织，便于按需查阅。

### [googology-story/](googology-story/)

《大数对决》小说创作知识库 skill。把上述大数理论转译为架空康熙时代的修仙式武侠体系：

- **世界观**：门派、人物、道具、修为体系
- **名号对照表**：「书中名号 ↔ 真实数学概念」唯一权威映射
- **名号描述**：每个名号对应的逻辑 / 数学描述（JSON 库 + 查询脚本）
- **主线情节**：段一（童年）→ 段五（长生）的完整大纲

## 使用方式

将所需 skill 文件夹放入 Claude Code 的 skills 目录（通常是 `~/.claude/skills/`），重启 Claude Code 即可识别。

> 注：`googology/SKILL.md` 中部分路径仍指向作者本机的 `C:\Users\dongwenchen\.claude\skills\googology\knowledge_base\`，复用时请按实际路径调整。
