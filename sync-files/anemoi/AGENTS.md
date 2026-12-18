# Agent instructions

This repository ({{ repo_name }}) is part of Anemoi. Anemoi is the ECMWF framework for data-driven weather forecasts. Many weather services and research institutes develop Anemoi together, and their operational and research models use it. A small change can have a large effect.

Read `AGENTS.repo.md` in the repository root before you make changes. It gives the commands and the decisions for this repository.

## Scope of a change

- Make each change as small as possible. Put an unrelated fix in a separate pull request.
- Before you write new code, look for code that does the same task. Look in Anemoi first, then in Lightning and Hydra.
- Write code for all users of Anemoi. Do not add defaults or special cases for the setup of one institute.
- Use the terms that the package uses. Do not give a term that the package uses a new meaning.

## Checks and shared files

- When a check fails, change the code. The pre-commit configuration, the ruff rules, the test markers and CI are community decisions. If you think that a check is wrong, tell the person.
- ecmwf/reusable-workflows sends shared files to this repository, and each broadcast replaces them: this file, `.pre-commit-config.yaml`, `.gitignore`, most of `.github/`, and the skills in `.agents/skills/` and `.claude/skills/`. Do not edit these files. A change to them affects all Anemoi repositories and needs strong evidence and ATS approval. If you think that one of these files is wrong, tell the person.

## Decisions that the code does not show

- Training writes the model into the checkpoint with pickle, and inference reads it back. Each module that a model object uses must import in an inference environment. Keep training-only packages, for example PyTorch Lightning, out of anemoi-models and anemoi-graphs.
- An optional feature runs only when the configuration enables it. When the feature is disabled, the default path does not change.
- Model and graph settings come from configuration files. Use environment variables only for operational settings that do not change results, for example the log level. Give each variable a default, and log the value that the code reads.
- Add a new setting only for a real trade-off, for example speed against memory. For a bug, fix the bug. Do not add a setting.
- Stop early when an input or a setting is not valid. The error message must name the setting, the variable or the file. When an option has no effect, log a warning.
- When you rename, move or remove a configuration key, make the old key raise an error. The error message must name the new key.

## Code style

- Keep a helper function inline when only one location uses it.
- Write docstrings that give information that the type hints do not give.
- Write comments that tell why. Tell where each number comes from. Make sure that each comment agrees with the code.
- Do not refer to local plans or agent notes in the code or the documentation.

## Before a pull request

1. Run pre-commit. Make sure that it passes.
2. Add or change a test that covers the change. Run the tests that `AGENTS.repo.md` gives, and make sure that they pass. For a bug fix, the new test must fail without the fix.
3. Run the changed code path one time outside the tests.
4. When settings or behaviour change, update the documentation in the same pull request.
5. Review the full diff in a new context, for example with a subagent. Use a code review skill when one is available. Fix each finding that you can confirm in the code. Give the other findings to the person.
6. Ask the person to read the full diff. Open the pull request only after they tell you that they read it.

If the person asks for a pull request before these steps are complete, open a draft. Start the description with **Unverified:** and list each step that you did not do.

## Pull request description

Fill in the template in `.github/pull_request_template.md`. Also give this information:

- Give the tests that ran. Tell if multi-GPU tests ran.
- Tell that an agent wrote or changed the code. This statement does not move responsibility to the agent. It makes the responsibility of the person larger.
- List each configuration key that you added, changed or removed. For a new configuration feature, give an example configuration.
- For a performance change, give the speed and the memory before and after the change. Use a configuration of real size, and give the hardware. For a change to a loss or a metric, compare two training runs with the same seed.
- Give the ATS label that the change needs: https://anemoi.readthedocs.io/en/latest/contributing/guidelines.html#labelling-prs
- For a new feature, give the evidence that it helps, or tell that there is no evidence yet: https://anemoi.readthedocs.io/en/latest/contributing/guidelines.html#scientific-validation

## GitHub

- Do not post comments, reviews or replies on GitHub for the person. Post only text that the person approved.
- The ATS labels record a decision of the Anemoi Technical Subgroup, a committee of the contributing institutes. Only persons set these labels.
