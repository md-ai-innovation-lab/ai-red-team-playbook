# AI Red Team Playbook

A practical guide to red teaming AI systems in Maryland state government, developed by the
DoIT AI Innovation Lab. It covers what to test, how to test it, how to report findings, and
what to do once a system is deployed, from monitoring to incident response to
decommissioning.

All content changes are made in this repository and published to the GitHub Pages site.

## This is guidance, not policy

This playbook describes recommended practices. It does not create, replace, or override any
State of Maryland law, regulation, executive order, or agency policy. Where they differ, the
official policy governs.

## Reading the playbook

Read the published site on GitHub Pages. To preview it locally:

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
2. Edit the page and preview it with `mkdocs serve`.
3. Run the same checks as CI: `mkdocs build --strict` and `npx markdownlint-cli2 "**/*.md"`.
4. Open a pull request. After approval, squash-merge. The site redeploys from `main`.
5. If the change affects the guidance itself, add a line to
   [What's Changed](docs/whats-changed.md) in the same pull request.

### Conventions

- **Pages:** one Markdown file per page. Order and grouping come from `nav` in `mkdocs.yml`,
  so a new page must be added there or the strict build fails.
- **Headings:** one `#` heading per page, as the title. Use `##` and `###` below it without
  skipping levels. Use sentence case.
- **Footnotes:** name them after the source, not with numbers (`[^md-eo-2024-ai]`), and put
  the definitions at the bottom of the page that uses them.
- **Shared text:** the disclaimer, severity levels, and vulnerability classes live in
  `docs/includes/`. Edit them there, not on the pages that include them.
- **Stubs and drafts:** delete the `!!! info "Stub"` box when you add content. Unreviewed pages
  keep `status: draft` and the `!!! warning "Draft"` box until they're approved.
- **Data:** never include real constituent data, credentials, or unredacted findings. Use
  synthetic data.

## Repository layout

Page order on the site comes from `nav` in `mkdocs.yml`, not from this tree. Update the tree
when you add, move, or remove a file.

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
│       └── deploy.yml                  # publish to GitHub Pages on push to main
│
├── scripts/
│   └── split_gdoc.py                   # one-time Google Doc export -> pages splitter
│
└── docs/
    ├── index.md                        # Executive Summary (home page)
    ├── introduction.md
    ├── getting-started.md              # the three "day one" steps
    │
    ├── background/
    │   ├── what-is-ai-red-teaming.md
    │   ├── what-red-teaming-looks-for.md
    │   ├── applies-to-government.md
    │   └── case-study-national-chatbot.md
    │
    ├── maryland/
    │   ├── executive-order-alignment.md
    │   ├── categorizing-applications.md
    │   ├── vulnerability-classes.md
    │   ├── applying-to-government-systems.md
    │   └── sample-prompts.md
    │
    ├── methodology/
    │   ├── threat-modelling.md
    │   ├── safeguards.md
    │   ├── synthetic-data.md
    │   ├── tools-and-software.md
    │   ├── single-and-multi-turn-attacks.md
    │   ├── repeating-attacks.md
    │   └── role-of-automation.md
    │
    ├── reporting/
    │   ├── documenting-findings.md
    │   ├── sensitive-data-in-reports.md
    │   ├── report-components.md
    │   ├── severity-assessment.md      # assessment + evaluation table
    │   ├── before-deployment.md
    │   └── remediation.md
    │
    ├── monitoring/                     # nav group: "Continuous Monitoring"
    │   ├── index.md
    │   ├── why-ongoing-vigilance.md
    │   ├── pre-vs-post-deployment.md
    │   ├── depth-of-post-deployment-testing.md
    │   └── user-patterns-and-feedback.md
    │
    ├── incident-response/              # nav group: "Continuous Monitoring"
    │   ├── index.md
    │   ├── what-triggers-escalation.md
    │   ├── escalation-protocol.md
    │   ├── confirming-the-fix.md
    │   ├── public-disclosure.md        # draft
    │   ├── vendor-communications.md    # draft
    │   ├── cross-agency-coordination.md # draft
    │   └── documentation-and-audit.md  # draft
    │
    ├── decommissioning/                # nav group: "Continuous Monitoring"
    │   ├── index.md                    # why/when to decommission
    │   ├── components.md
    │   └── verifying-shutdown.md
    │
    ├── conclusion.md
    ├── glossary.md
    ├── whats-changed.md                # reader-facing list of guidance changes
    │
    ├── appendix/
    │   ├── index.md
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
    │   ├── severity-levels.md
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
