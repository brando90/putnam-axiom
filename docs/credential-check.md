# Credential check

Evaluation scripts read `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, and
`DEEPSEEK_API_KEY` from the environment. Keep their values outside this
repository. Do not put values in source files, notebooks, logs, or commit
messages.

Enable the local push check once per checkout:

```sh
git config core.hooksPath .githooks
```

Before committing, inspect the staged changes:

```sh
python3 scripts/check_secrets.py --staged
```

The hook checks added lines in every outgoing commit, including an intermediate
commit whose credential is removed by a later commit. It reports only filenames
and line numbers. The check catches common credential formats and private key
files; it cannot recognize every secret. Ignoring a key file does not untrack a
file already committed.

Removing a value from a branch does not remove it from older commits or revoke
it with its provider. Previously published credentials need a separate provider
revocation check.
