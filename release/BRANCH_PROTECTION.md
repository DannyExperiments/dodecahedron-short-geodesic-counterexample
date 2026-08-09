# Branch-protection configuration

After the repository is public, protect the branch pattern:

```text
main
```

Recommended classic rule:

- require a pull request before merging;
- require status checks to pass;
- require branches to be up to date before merging;
- require conversation resolution;
- require linear history;
- do not allow force pushes;
- do not allow deletions; and
- apply the rule to administrators unless an explicit emergency exception is
  approved.

Required checks after their first successful run:

```text
Verify public candidate
Replay exact certificate
Rebuild manuscript PDF
```

No Lean check is authorized because no scope-matched theorem has been
kernel-checked.
