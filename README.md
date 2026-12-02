# Maryland AI Red Team Playbook

A practical guide to red teaming AI systems in Maryland state government, developed by the
DoIT AI Innovation Lab. It covers what to test, how to test it, how to report findings, and
what to do once a system is deployed, from monitoring to incident response to
decommissioning.

All content changes are made in this repository. A copy is pushed to a public github.com
repository, which publishes the site (see [Publishing the site](#publishing-the-site)).

## This is guidance, not policy

This playbook describes recommended practices. It does not create, replace, or override any
State of Maryland law, regulation, executive order, or agency policy. Where they differ, the
official policy governs.

## Reading the playbook

Read the published site at <https://md-ai-innovation-lab.github.io/ai-red-team-playbook/>. To preview it
locally:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000>.

## Maintaining the playbook

This repository is maintained internally by the AI Innovation Lab.

### Making a change

1. Branch from `main` (`docs/<short-description>` or `fix/<short-description>`).
2. Edit the subsection file and preview it with `mkdocs serve`.
3. Run the same checks as CI: `mkdocs build --strict` and `npx markdownlint-cli2 "**/*.md"`.
4. Open a pull request. After approval, squash-merge.
5. If the change affects the guidance itself, add a line to
   [What's Changed](docs/whats-changed.md) in the same pull request.
6. Publish the merged change (see below). Merging here does not update the public site on
   its own.

### Publishing the site

This repository is where all editing and review happens. The public site is built from a
copy in a separate github.com repository,
[md-ai-innovation-lab/ai-red-team-playbook](https://github.com/md-ai-innovation-lab/ai-red-team-playbook).
Only organization members with write access can push to it, and a ruleset on its `main` branch
should block force pushes and deletion.

- **Public repository:** `https://github.com/md-ai-innovation-lab/ai-red-team-playbook`
- **Site on GitHub Pages:** <https://md-ai-innovation-lab.github.io/ai-red-team-playbook/>
- **Official address:** <https://ai.maryland.gov/ai-red-team-playbook/>. The
  `ai.maryland.gov` web server proxies this path to the GitHub Pages site. The Pages
  **Custom domain** setting stays empty, because a custom domain would redirect the
  `github.io` address and break the proxy. `site_url` in `mkdocs.yml` must match this
  address.

One-time setup on your machine:

```bash
git remote add public https://github.com/md-ai-innovation-lab/ai-red-team-playbook.git
```

If you added the remote before the repository moved to the `md-ai-innovation-lab`
organization, point it at the new address:

```bash
git remote set-url public https://github.com/md-ai-innovation-lab/ai-red-team-playbook.git
```

After each merge to `main`, push the merged `main` to the public repository:

```bash
git checkout main
git pull origin main
git push public main
```

The push runs the **Deploy** workflow in the public repository, which builds the site and
publishes it to GitHub Pages. If no run starts, open **Actions → Deploy → Run workflow** in
the public repository. Never force-push to `public`. If a push is rejected, pull from
`origin` first.

### Conventions

- **Pages and subsections:** each main section is one scrolling page on the site, and each
  subsection is its own file. A section page (for example `docs/background/index.md`) is just
  a title and a list of `--8<-- "background/what-is-ai-red-teaming.md"` lines, in order. To
  add a subsection, create its file and add a `--8<--` line for it to the section page.
  `nav` in `mkdocs.yml` lists only the section pages.
- **Excluded files:** subsection files aren't built as pages on their own. They're listed in
  `exclude_docs` in `mkdocs.yml`. A new folder of subsections needs adding there.
- **Headings:** a subsection file starts with a `##` title, or `###` for files under
  `monitoring/`, `incident-response/`, and `decommissioning/`, which sit one level deeper on
  the Continuous Monitoring page. Go down one level at a time below that. Use sentence case.
  The sidebar shows `##` and `###` headings.
- **Links:** link to a subsection by its section page and heading anchor, for example
  `background/index.md#what-is-ai-red-teaming`, not to the subsection file. The strict build
  fails on anchors that don't exist.
- **Footnotes:** put definitions at the bottom of the subsection file that uses them. On the
  site, all the footnotes for a page are listed together at the bottom of that page, so
  footnote labels must be unique across every subsection on the page. Numbered footnotes
  pasted from the Google Doc are fine, because the Doc numbers them across the whole document.
  Name new footnotes after their source (`[^md-eo-2024-ai]`).
- **Shared text:** the not-policy disclaimer and vulnerability class list live in
  `docs/includes/`. Edit them there, not on the pages that include them.
- **Stubs and drafts:** delete the `!!! info "Stub"` box when you add content. Unreviewed
  subsections keep the `!!! warning "Draft"` box until they're approved.
- **Data:** never include real constituent data, credentials, or unredacted findings. Use
  synthetic data.

## Repository layout

Page order on the site comes from `nav` in `mkdocs.yml`, and the order of subsections
within a page from the `--8<--` lines in its section page, not from this tree. Update the tree when
you add, move, or remove a file.

```text
ai-red-team-playbook/
├── mkdocs.yml                          # site config; nav sets page order and grouping
├── README.md                           # this file
├── CITATION.cff                        # how to cite the playbook
├── LICENSE                             # code: MIT
├── LICENSE-CONTENT                     # text: CC BY 4.0 (pending counsel review)
├── requirements.txt                    # pinned MkDocs Material and extensions
├── .markdownlint-cli2.yaml             # Markdown lint rules
├── .gitignore
│
├── .github/
│   ├── CODEOWNERS                      # per-section reviewers
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── ISSUE_TEMPLATE/
│   │   ├── report-an-error.yml
│   │   └── suggest-a-probe.yml
│   └── workflows/
│       ├── build.yml                   # mkdocs build --strict + markdownlint
│       ├── linkcheck.yml               # lychee on PRs and weekly
│       └── deploy.yml                  # publish to GitHub Pages (runs in the public repo)
│
├── scripts/
│   └── split_gdoc.py                   # one-time Google Doc export -> subsection splitter
│
└── docs/
    ├── index.md                        # page: Executive Summary (home page)
    ├── introduction-and-getting-started.md  # page: pulls in the two files below
    ├── introduction.md
    ├── getting-started.md              # the three "day one" steps
    │
    ├── background/
    │   ├── index.md                    # page: pulls in the files below
    │   ├── what-is-ai-red-teaming.md
    │   ├── what-red-teaming-looks-for.md
    │   ├── applies-to-government.md
    │   └── case-study-national-chatbot.md
    │
    ├── maryland/
    │   ├── index.md                    # page: pulls in the files below
    │   ├── executive-order-alignment.md
    │   ├── categorizing-applications.md
    │   ├── vulnerability-classes.md
    │   ├── applying-to-government-systems.md
    │   └── sample-prompts.md
    │
    ├── methodology/
    │   ├── index.md                    # page: pulls in the files below
    │   ├── threat-modelling.md
    │   ├── safeguards.md
    │   ├── synthetic-data.md
    │   ├── tools-and-software.md
    │   ├── single-and-multi-turn-attacks.md
    │   ├── repeating-attacks.md
    │   └── role-of-automation.md
    │
    ├── reporting/
    │   ├── index.md                    # page: pulls in the files below
    │   ├── documenting-findings.md
    │   ├── sensitive-data-in-reports.md
    │   ├── report-components.md
    │   ├── severity-assessment.md      # assessment + evaluation table
    │   ├── before-deployment.md
    │   └── remediation.md
    │
    ├── continuous-monitoring/
    │   └── index.md                    # page: pulls in the three folders below
    │
    ├── monitoring/                     # on the Continuous Monitoring page
    │   ├── why-ongoing-vigilance.md
    │   ├── pre-vs-post-deployment.md
    │   ├── depth-of-post-deployment-testing.md
    │   └── user-patterns-and-feedback.md
    │
    ├── incident-response/              # on the Continuous Monitoring page
    │   ├── overview.md
    │   ├── what-triggers-escalation.md
    │   ├── escalation-protocol.md
    │   └── confirming-the-fix.md
    │
    ├── decommissioning/                # on the Continuous Monitoring page
    │   ├── overview.md                 # why/when to decommission
    │   ├── components.md
    │   └── verifying-shutdown.md
    │
    ├── conclusion.md                   # page
    ├── glossary.md                     # page
    ├── whats-changed.md                # not published (excluded in mkdocs.yml)
    │
    ├── appendix/
    │   ├── index.md                    # not published (excluded in mkdocs.yml)
    │   ├── a-sample-prompt-cards.md
    │   ├── a-red-teaming-diagram.md
    │   ├── a-threat-model-example.md
    │   ├── a-prompt-tracking-example.md
    │   ├── a-remediation-steps.md
    │   ├── a-emergency-levels.md
    │   ├── a-escalation-matrix.md
    │   ├── a-decommissioning-checklist.md
    │   ├── a-decommissioning-report.md
    │   ├── b-templates.md              # links to the downloadable templates
    │   └── impact-scoring-cvss.md      # draft
    │
    ├── templates/                      # Appendix B downloads
    │   ├── tools-techniques-log.csv
    │   └── prompt-tracking.csv
    │
    ├── includes/                       # snippets reused across pages (not pages)
    │   ├── disclaimer-not-policy.md
    │   └── vulnerability-class-list.md
    │
    ├── assets/
    │   ├── images/
    │   │   └── sample-prompt-cards/
    │   └── stylesheets/
    │       └── extra.css
    │
    └── overrides/                      # theme overrides (empty for now)
```

## License

- Text in `docs/` is licensed under [CC BY 4.0](LICENSE-CONTENT).
- Code (scripts, workflows, config) is licensed under the [MIT License](LICENSE).

To cite the playbook, see [CITATION.cff](CITATION.cff).
