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

| Path | Contents |
| ---- | -------- |
| `mkdocs.yml` | Site config and the navigation, which sets page order and grouping |
| `docs/` | One Markdown file per page, grouped by section |
| `docs/includes/` | Snippets reused across pages (disclaimer, severity levels, vulnerability classes) |
| `docs/templates/` | Downloadable templates (Appendix B) |
| `docs/whats-changed.md` | Reader-facing list of changes to the guidance |
| `scripts/split_gdoc.py` | One-time tool that split the original Google Doc into pages |
| `.github/` | Issue and PR templates, CODEOWNERS, and CI workflows |

## License

- Text in `docs/` is licensed under [CC BY 4.0](LICENSE-CONTENT).
- Code (scripts, workflows, config) is licensed under the [MIT License](LICENSE).

To cite the playbook, see [CITATION.cff](CITATION.cff).
