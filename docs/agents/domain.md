# Domain Docs

本文件规定工程 skill 如何读取本仓库的领域文档。

## 开始探索前读取

- 根目录的 `GLOSSARY.md`
- 根目录的 `docs/adr/` 中涉及当前工作区域的 ADR

如果这些文件不存在，静默继续；不要主动要求预先创建。领域术语或架构决策真正确定时，再由 domain-modeling skill 按需创建。

## 文件结构

本仓库采用 single-context 布局：

```text
/
├── GLOSSARY.md
├── docs/adr/
└── src/
```

## 使用 glossary 术语

在 issue 标题、重构提案、假设或测试名称中描述领域概念时，使用 `GLOSSARY.md` 中定义的术语。如果所需概念尚未定义，应先判断是否在创造项目未使用的语言，或记录为真正的领域术语缺口。

## 标记 ADR 冲突

如果输出与现有 ADR 矛盾，应明确指出，不要静默覆盖。例如：

> 与 ADR-0007 冲突，但由于……值得重新讨论。
