# Experimental skills

Work-in-progress skills and skills that depend on private tools live here as `experimental/<name>/SKILL.md`. They
install with every other skill.

- List each one in `.claude-plugin/plugin.json`, like any other skill.
- Add `agents/openai.yaml` as for any other skill.

To promote a skill, move it to `external_tools/` or `main_workflow/` and update
its path in `.claude-plugin/plugin.json`.

Experimental skills include `xiuqi-clean-up` and three skills that depend on private tools: `xp-fge`, `xp-reporter-assay`, and `xp-seq2func-model`.
