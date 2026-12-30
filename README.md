# Applied Learning Coach

[English guide](GUIDE.en.md) · [中文说明](#中文说明)

A Codex skill for guided study across software projects and courses. It helps you trace real examples, explain the reasoning yourself, and test what you can do independently. With a writable Obsidian vault, each completed lesson gets a linked note, a progress update and a review date.

## Quick start

Clone the skill once in a terminal with Git installed.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/cosmicpoii/applied-learning-coach.git "$HOME/.agents/skills/applied-learning-coach"
```

Open a Codex session with access to your project and vault. Replace the example paths with your own. Use your preferred teaching language.

> $applied-learning-coach Teach me in English. Use my vault at /path/to/vault. Connect Projects/Store.md and Lessons/Checkout.md. Walk me through one checkout request, then ask me to predict what happens if payment fails.

| Study goal | Try this |
| --- | --- |
| Frontend | Trace the state changes when a user filters a product list. |
| Algorithms | Ask me to solve a graph problem without hints, then test one edge case. |
| Machine learning | Use my slides to explain data leakage and give me a new dataset to diagnose. |
| Design review | Change one requirement and ask me to defend a new design. |

## What gets saved

After a section, the coach writes a self-contained note with reasoning, a worked example, links to relevant prior notes and retrieval questions. It updates the index and review log in the same session. A finished explanation stays unverified until you demonstrate understanding. Follow-up answers update the existing lesson.

The coach needs local write access and an active session. It does not run a background scheduler. The optional Python helper only creates an initial index. Keep personal notes outside this repository. See the [English guide](GUIDE.en.md) for setup, review rules and troubleshooting.

## 中文说明

这是一款适用于不同项目和课程的 Codex 学习教练。首次安装使用上方命令。如果已经通过 Git 安装，在终端执行下方命令更新。

```sh
git -C "$HOME/.agents/skills/applied-learning-coach" pull --ff-only
```

在能读写笔记库的 Codex 会话中指定你的项目和课程。已有学习索引时，直接从上次的进度继续。

> $applied-learning-coach 接着上次的进度，带我读一次请求的完整执行过程。先解释关键设计，再让我独立预测异常情况。

每讲完一小节，教练会整理原理、具体例子、易错点和自测题，用双链关联已有概念，并更新学习索引和复习计划。没做过独立练习的内容会标为待验证。日后补答会更新同一节，保留原笔记、个人批注和卡片。无法写入时会明确说明。关闭会话后不会后台运行。

## Acknowledgments

The teaching approach draws inspiration from [Learn with Feynman](https://github.com/lemonbombfall/learn-with-feynman), [Learn Codebase](https://github.com/ktaletsk/learn-codebase), [Socratic Tutor](https://github.com/asmamest/socratic-tutor) and [Agent Tutor](https://github.com/Mohamed-El-Sharqawy/agent-tutor).
