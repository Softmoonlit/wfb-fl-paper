# Issue tracker：本地 Markdown

本仓库的问题和规格说明存放在 `.scratch/` 中。

## 约定

- 每个 feature 使用一个目录：`.scratch/<feature-slug>/`
- 规格说明位于 `.scratch/<feature-slug>/spec.md`
- 实现 issue 使用 `.scratch/<feature-slug>/issues/<NN>-<slug>.md`，每个 ticket 一个文件，编号从 `01` 开始
- 每个 issue 文件顶部附近使用 `Status:` 行记录 triage 状态；角色与标签映射见 `triage-labels.md`
- 评论和对话历史追加在文件末尾的 `## Comments` 标题下

## 发布到 issue tracker

当 skill 要求发布到 issue tracker 时，在 `.scratch/<feature-slug>/` 下创建文件；目录不存在时一并创建。

## 获取 ticket

读取用户指定路径或 issue 编号对应的文件。

## Wayfinder 文件约定

- Map：`.scratch/<effort>/map.md`，正文包含 Notes、Decisions-so-far、Fog
- Child ticket：`.scratch/<effort>/issues/NN-<slug>.md`，正文包含问题，并用 `Type:` 记录 `research`、`prototype`、`grilling` 或 `task`
- 阻塞关系：在文件顶部附近使用 `Blocked by: NN, NN`
- Frontier：优先选择编号最小的、开放、未阻塞且未认领的 issue
- Claim：设置 `Status: claimed` 后再开始工作
- Resolve：在 `## Answer` 下追加答案，将状态设为 `resolved`，再把摘要和链接追加到 map 的 Decisions-so-far
