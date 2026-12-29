# Applied Learning Coach

A bilingual Codex skill for learning software engineering through guided code tracing, teach-back, independent practice and spaced review.

## 使用

在 Codex 选择 Applied Learning Coach，或输入 `$applied-learning-coach` 并附上目标。

- 初学项目时试试「用一次真实请求带我逐行读代码。解释每一行为什么存在，讲完一个函数先停下来让我预测。」
- 算法复习时试试「不提示解法，先让我独立写。检查复杂度和边界，再给一个变式。」
- 面试前试试「用英文追问一个真实的设计取舍，听完我的回答再点评。」

## Mac 本地安装

已能在个人 Skills 中选择本技能时，无需重复安装。否则使用有权读取该私有仓库的 GitHub CLI 账号运行以下命令。若同名目录存在，先检查已有版本。

```sh
mkdir -p "$HOME/.agents/skills"
gh repo clone cosmicpoii/applied-learning-coach "$HOME/.agents/skills/applied-learning-coach"
```

## Obsidian

在能访问笔记库的本地 Codex 会话中说「连接我的 Order-Tracker 和 Lecture1，核对课程后创建索引」。脚本需 Python 3.9+，只用标准库。也可在仓库根目录运行以下命令预览。

```sh
python3 scripts/link_notes.py
```

核对路径后加 `--apply` 创建学习索引。重名时用 `--vault` 指定库，`--project` 和 `--lecture` 指定库内相对路径。脚本只建索引，后续复习记录由本地教练在学习时维护，不启动后台任务。个人笔记不随此仓库分发。

## 设计参考

独立编写的教学流程，借鉴以下项目的学习方法。

- [Learn with Feynman](https://github.com/lemonbombfall/learn-with-feynman)
- [Learn Codebase](https://github.com/ktaletsk/learn-codebase)
- [Socratic Tutor](https://github.com/asmamest/socratic-tutor)
- [Agent Tutor](https://github.com/Mohamed-El-Sharqawy/agent-tutor)
