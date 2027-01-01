# launch-skills

[English](README.md) | 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.png">
  <img src="assets/hero-zh-light.png" alt="产品准备好了吗？先弄清楚，再去首发。近期 4,795 条 Show HN 里，一半不超过 2 分，5.9% 达到 10 分，72% 没有评论。">
</picture>

帮你在 Show HN 和 Product Hunt 首发的 agent skills：先判断产品准备好没有，再根据事实做准备，最后如实看结果。

```text
/plugin marketplace add fujiezee/launch-skills
/plugin install launch-skills@launch-skills
```

然后说：*“这个仓库适合发 Show HN 还是 Product Hunt？”*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-zh-dark.png">
  <img src="assets/loop-zh-light.png" alt="每个网站分开判断，根据事实做准备，自己发布，再把结果和事先定的目标比较。">
</picture>

用虚构的产品试一遍：`python3 examples/demo.py`。

## Skills

| Skill | 可以让它做什么 |
|---|---|
| `launch-fit` | 每个网站分开判断：可以发、先补什么，或者不适合 |
| `launch-prep` | 收集事实、找出缺口、起草 Product Hunt 文案，或检查你写的 Show HN |
| `launch-replies` | 为难答的问题做准备，看懂收到的评论 |
| `launch-review` | 把结果和你的目标、其他 Show HN 帖子比较 |
| `launch-traffic` | 保存仓库的 GitHub 流量（GitHub 只保留 14 天），比较发布前后各一周 |

## Hacker News 的文字由你自己写

Hacker News [禁止](https://news.ycombinator.com/newsguidelines.html)在帖子里放生成的文字，评论里连 AI 改过的文字也不行。所以这些 skill 只给事实、顺序、问题，并指出毛病，不提供任何现成的句子。帖子也不润色，这一点比官方规则更严。

Product Hunt 可以帮你写草稿。在我们能读到的公开规则里，没有提到 AI 写的文字。

## 它不会做的事

替你发布、评论或投票；向别人要票；冒充用户写评论；绕过账号限制或重新发布的时间限制；预测排名。

## 其他安装方式

Codex：

```bash
codex plugin marketplace add fujiezee/launch-skills
codex plugin add launch-skills@launch-skills
```

其他能读 `SKILL.md` 的 agent，可以装全部，也可以只装一个：

```bash
npx skills add fujiezee/launch-skills
npx skills add fujiezee/launch-skills --skill launch-fit
```

工具需要 Python 3.9 或更高版本，不用装别的包。这些 skill 不操作浏览器，工具本身不联网。只有 `launch-traffic` 需要登录：它用 GitHub 的 `gh` 工具读取你仓库的数据。

## 数据

事实、计划和结果保存在 `~/.launch-skills`（或 `$LAUNCH_SKILLS_HOME`）。你提供的文字，所用的 AI agent 也会看到。

## 它知道什么，不知道什么

- Show HN 的对照数据只覆盖四周，并标明日期。它说明一般结果是什么样，不解释原因。
- Product Hunt 没有对照数据，只和你自己的目标比。
- 克隆数不等于用户数，GitHub 也没说明是否排除机器人和自动测试。`launch-traffic` 每次显示时都会提醒。
- 它不会自动运行，只在你要求时保存流量。
- 一次首发只是一个结果。skill 不会告诉你哪种标题或哪一天有效。
- 网站规则读于 2026-12-27，附链接：[网站规则](shared/references/site-rules.md)。Product Hunt 的评论规则没能读到。
- 这是新项目。工具本身测过，但检查 agent 是否照做的[用例](evals)是编写的，修改后 86 个全部通过；还没有用在真实的首发上。

## 更多 skills

- [x-skills](https://github.com/fujiezee/x-skills)：发 X（Twitter）之前先预测，再看真实数据，留下对你账号有效的做法。
- [reddit-skills](https://github.com/fujiezee/reddit-skills)：在 Reddit 发帖前先查社区规则，并从被删的帖子里学习。
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills)：把真实经历写成小红书笔记，再从自己的数据里学习。
- [interview-skills](https://github.com/fujiezee/interview-skills)：规划用户访谈，逐字核对原话，按人数统计大家真正做过什么。
- [appstore-skills](https://github.com/fujiezee/appstore-skills)：提交前对照苹果审核指南检查 App，被拒后写出引用准确的回复。
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme)：把项目真实的运行结果做成会动的 README 首图，并让别人搜得到它。

## 开发

```bash
python3 tools/sync.py                    # 改过 shared/ 之后运行
python3 -m unittest discover -s tests
python3 tools/build_baseline.py          # 重新统计 Show HN，然后运行 sync.py
python3 evals/run.py fit                 # 还有 triggers、hn、ph、review；会用你的 Claude 账号
python3 tools/render_images.py           # 重新画图，需要 Chrome
```

MIT 许可证。
