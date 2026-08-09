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
```

Add the PDF or Lean job only after that workflow exists, passes on `main`, and
its path filters cannot leave a required check permanently pending.

