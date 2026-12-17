# Experimental-Support · 实验辅助（ES）

**给长期科研实验留下一份能接手的总账，把错误变成可验证的约束，把时间留给能改变结论的工作。**

Experimental-Support is a Codex skill for experiment handover, failure recovery and periodic scope review. It works alongside existing research and execution skills.

ES 源于后量子密码实验中反复出现的三个问题。换个对话后要从头找进度，同一个工程错误一再发生，原本服务于研究的检查逐渐挤占了实验。它也适用于需要跨会话、跨工作树或多人接续的其他研究项目。

## 三件优先做的事

| 保障 | 解决什么问题 | 怎么做 |
|---|---|---|
| **项目全局约束** | 不同执行者遵守不同规则，临时批准被误用到下一批 | 区分长期约束、当次授权和历史记录，明确触发、停止、解除及退役条件 |
| **原位纠错册** | 修复成功后找不到首失败，或每次出错都从头重跑 | 保留原始证据和成本，追问为什么漏检，用针对性的正负例验证最小修复 |
| **总账兼实验交接** | 新对话难以判断哪些做完、哪些可复用、下一步能否执行 | 由首页给出主问题、最后可信状态、证据入口、资源余量、未完成步骤和授权边界 |

实验设计、统计和编程可以继续使用自己的技能。ES 负责上述保障，避免每个工具都再建一套审查和记录流程。

## 直接这样用

```text
$es 从总账接手。只读确认上次停在哪里、哪些结果能沿用、下一步是否已获批。

$experimental-support 为当前项目建立最小实验约束、纠错册和可交接的总账，保留现有文件。

ES 纠错。计算已完成，报告解析失败。记录首失败，定位哪些步骤失效，在批准范围内最小恢复。

ES 复盘。回看本阶段哪些工作改变了结论，哪些重复，哪些只改善局部指标。给出停止和重启条件。

ES 配合我的实验设计技能。它负责方案和样本，你负责边界、失败处理及总账。只做计划。
```

### 平时接续，到期复盘

默认从上次复盘起 **7 天或 10 轮有效实验对话**，先到者触发一次。项目可修改。只有有新进展时才在自然断点复盘。明确要求时可立即复盘。

- 一轮用户请求和相应交付最多计一次。工具调用、内部模型往返和没有进展的续聊不计。
- 新会话先从总账接手，不自动通读历史。跨会话计数以项目保存的信息为准。没有基准时从当前起算。
- 重要风险立即处理。日常调用不强制全程复盘，也不创建后台定时任务。

例如，一个局部误差项上界下降，完整系统仍未达到目标。ES 会先检查现有数据能否回答“即使这一项降到零，其余部分能否满足目标”。若仍不够，就保留局部成果，指出主导项和继续投入需要的新证据。上界过宽也不代表实际运行失败。

## 安装

将 [experimental-support](experimental-support/SKILL.md) 整个目录复制到当前 Codex 的技能目录。需要 `$es` 简写时，把 [es](es/SKILL.md) 也复制进去，两个目录保持同级。若已存在同名技能，先比较内容，勿直接覆盖。

| 环境 | 常用安装位置 |
|---|---|
| Windows | `%USERPROFILE%\.codex\skills\` |
| Linux、macOS、WSL | `~/.codex/skills/` |
| 已自定义 Codex 主目录 | `$CODEX_HOME/skills/` |

在实际使用的环境安装。Windows 和 WSL 分开运行 Codex 时，各自在本端安装。新会话中使用 `$experimental-support` 或 `$es`。自然语言也可称“实验辅助”或在实验语境下称“ES”。快捷入口只引用主技能，不维护第二套规则。

## 文件与协作

- [实验约束和纠错模板](experimental-support/references/controls.md)
- [跨对话总账与转接模板](experimental-support/references/ledger.md)
- [按周期复盘与分支取舍](experimental-support/references/review.md)
- [GPT、Codex CLI 和其他技能的协作](experimental-support/references/collaboration.md)
- [可选的后量子密码实验方法](experimental-support/references/pqc.md)

优先调用 API、命令行和项目原生接口。需要协作时，规划方从总账划定问题和权限，执行方返回原始证据、实际用量和恢复点，指定一方更新总账。可由单个 Codex 会话完成，不依赖 GUI 自动化、付费桥接服务或特定密码库。

可选的 [只读核对脚本](experimental-support/scripts/check_ledger.py) 使用 Python 3.10+ 标准库。它只比较指定 JSON 字段及显式选择文件的 SHA-256，不执行实验，也不能替代科学复核。用 `python -B experimental-support/scripts/check_ledger.py --help` 查看参数。

安装技能不会授予新实验权限，不会自行改写项目规则或上传研究记录。公开分享时仅包含通用模板和脱敏示例，私钥、原始诊断和内部日志应保留在受控环境中。
