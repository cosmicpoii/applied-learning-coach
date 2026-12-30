# Applied Learning Coach

[English guide](GUIDE.en.md) · [中文说明](#中文说明)

A Codex skill for people who write their own notes. Keep using the book, slides, HTML lesson, problem set or repository you already chose. The coach checks your reasoning, connects your notes in Obsidian and tracks progress and spaced review.

## Start with your own materials

Install once with Git. Open a new Codex conversation with access to your materials and, for note updates, a writable vault.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/cosmicpoii/applied-learning-coach.git "$HOME/.agents/skills/applied-learning-coach"
```

Already installed from GitHub? Update the existing copy with the command below. Keep the current vault and index.

```sh
git -C "$HOME/.agents/skills/applied-learning-coach" pull --ff-only
```

> $applied-learning-coach My primary source is the statistics course PDF. I finished reading section 2. My notes are in Courses/Statistics.md. Check my claims against that section and connect related concepts.

| Request | Default behavior |
| --- | --- |
| Continue studying | Locate the next verified passage in the existing source, give one reading goal and wait. |
| Check my notes | Explain consequential errors or omissions in chat. You make the corrections. |
| Link this section | Link existing phrases to verified concepts without changing visible wording. |
| Review my progress | Track reading, note writing and independent recall separately. Schedule review from actual performance. |

The coach does not produce parallel lessons, extra reading lists or rewritten notes by default. Prior AI drafts stay untouched. Local writes require an active session with access to the vault. Say “chat only” to skip them. See the [English guide](GUIDE.en.md) for examples and setup.

## 中文说明

沿用你选择的材料和原章节顺序。你负责阅读和写笔记，教练负责检查理解、关联已有知识点、记录进度和安排复习。上方第一组命令用于首次安装，第二组用于更新已有副本。更新后沿用原笔记库，无需重新初始化。

> $applied-learning-coach 以我的课程 HTML 为主，继续上次的位置。

教练只定位到原材料中的下一处，给出一个阅读目标后等待。它不会自行开新课、生成另一份讲义或把旧的 AI 笔记视为已学进度。

> $applied-learning-coach 我写完第 3 节了，按上一节的方式整理到关系图谱。

教练会在对话里指出需要你自己修正的问题，给原文已有短语加双链，保留显示文字、标题、图片、代码和横滑卡片。优先复用已有概念页。只有明确要求建节点或指定沿用已核实的独立节点模式时，才建仅含名称和来源链接的节点。

记录分为已读、已写笔记、独立验收三项。读完或写完不等于通过验收。复习日期随实际表现调整。不同课程分别记录，未授权写入时只在对话中反馈。关闭会话后无后台任务。

## Acknowledgments

The teaching approach draws inspiration from [Learn with Feynman](https://github.com/lemonbombfall/learn-with-feynman), [Learn Codebase](https://github.com/ktaletsk/learn-codebase), [Socratic Tutor](https://github.com/asmamest/socratic-tutor) and [Agent Tutor](https://github.com/Mohamed-El-Sharqawy/agent-tutor).

