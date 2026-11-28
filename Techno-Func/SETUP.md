# GitHub setup

Extract the ZIP and open a terminal inside the Techno-Func folder. For a truly empty remote:

```bash
git init -b main
git add .
git commit -m "Initialize Oracle Fusion knowledge base"
git remote add origin https://github.com/AlaaEldin-AbdelMonem/Techno-Func.git
git push -u origin main
```

If the remote already has commits, clone it first and copy the skeleton contents into the clone instead. Do not force push.

Recommended repository settings (manual): enable Issues, optionally Discussions, private vulnerability reporting if available, and a main branch ruleset requiring pull requests when appropriate. Set description to Oracle Fusion HCM techno-functional knowledge base, integrations, reporting, security and architecture. Suggested topics: oracle-fusion, oracle-hcm, oracle-sql, bi-publisher, fast-formula, oracle-integration-cloud, hdl, rbac, knowledge-base. Choose a license only after reviewing ownership and intended reuse.
