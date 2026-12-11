# Contributing to hydra

## Set up pre-commit locally

Install pre-commit in a Python virtual environment. From the repository root,
with that environment active, run:

```sh
python -m pip install pre-commit==4.7.0
pre-commit install
```

When upgrading pre-commit, update the version in the install command above and
in the [GitHub Actions workflow](.github/workflows/pre-commit.yml) in the same
pull request.

Run `pre-commit install` once per clone. The hooks run on staged files when you
commit. To run them before committing, stage your changes and run `pre-commit run`.
If a hook fixes a file, review the changes, stage the file again, and rerun the
checks before committing.

## Pull requests and merges

Every pull request must pass the checks in [`.pre-commit-config.yaml`](.pre-commit-config.yaml)
before it can be merged. Resolve any failures before merging, including failures
reported by the merge queue.

The [GitHub Actions workflow](.github/workflows/pre-commit.yml) checks files
changed by the pull request or merge queue entry. Maintainers must configure
`pre-commit` as a required status check in the target branch's GitHub ruleset or
branch protection settings.
