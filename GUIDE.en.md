# Applied Learning Coach · User guide

## Connect a course

After [installation](README.md), choose a Codex session with access to your learning materials and a writable Obsidian vault. Tell the coach your preferred language, vault root, project and starting point. The vault root contains the hidden .obsidian directory. Keep it separate from your source repository.

> $applied-learning-coach Use English. My course is Statistics. Use the vault at /path/to/vault and the notes Courses/Statistics.md and Week 2/Sampling.md. Teach me sampling bias using a small example, then give me one independent check.

For a collection of short concept notes, ask for a navigation page linking those files. For a second project, name the new project and its sources. The coach can reuse one index and track each project separately. If two courses have the same lesson title, specify their folders.

### Optional command-line setup

For a new index, run the following from the installed skill directory with Python 3.9 or newer. Supply both note paths relative to the vault even if they have simple filenames. Omitting them invokes legacy filename matching.

```sh
python3 scripts/link_notes.py --vault "/path/to/vault" \
  --project "Courses/Statistics.md" --lecture "Week 2/Sampling.md"
```

Inspect the preview. Add `--apply` to that command to create the index. If an index already exists, let the coach read and extend it. The helper only bootstraps links. Codex performs the ongoing writing.

## Work through a section

1. Start with the problem, the minimum prerequisites and a worked example. Ask for a line-by-line trace when studying code.
2. Explain the mechanism in your own words. The coach targets one gap at a time. Ask for the answer directly whenever necessary.
3. Try a changed example without hints. If you stop early, the coach records the unfinished step for the next session.

At each completed section, the coach writes under `Applied Learning Coach/` in the vault. The default filenames below are Chinese for compatibility with existing vaults. Lesson content follows your chosen language.

| Location | Purpose |
| --- | --- |
| 小节笔记/ | One reusable note per course section, including linked concepts, a worked example and self-checks |
| 学习索引.md | Links to sections, current progress, next action and review dates |
| Course-specific 复习记录.md | Evidence, hints, gaps, results and the next practice question |

A new answer updates the same lesson. A casual follow-up does not create a separate file. To skip writing for a session, say “Chat only today.”

## Interpret progress

An untested section stays unverified. Levels range from 0 (unable to start) through recognition, explanation and assisted completion to 4 (independent solution and verification) and 5 (teach the idea and handle unfamiliar variants). Promotion requires two independent checks, including delayed, unprompted recall.

Initial or assisted work is due the next day. Consecutive independent passes use intervals of 3, 7, 14 and 30 days. A failed check resets the interval to one day. Rereading alone does not postpone a due review.

## Verify and troubleshoot

Open the index and follow the new lesson link. Check that its prior-concept links resolve and the review date matches the course log. If writing fails, check the active vault, local file availability and Codex permissions. Keep the draft in the conversation and resume with a writable session. Do not commit personal notes to the skill repository. The coach checks due work during study sessions and sends no background reminders.
