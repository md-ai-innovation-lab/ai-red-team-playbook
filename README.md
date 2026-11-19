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

## Contributing

Found an error, or want to suggest a probe? Open an issue using one of the templates. To
change the text yourself, see [CONTRIBUTING.md](CONTRIBUTING.md) for the style guide and the
pull request process.

## Repository layout

| Path | Contents |
| ---- | -------- |
| `mkdocs.yml` | Site config and the navigation, which sets page order and grouping |
| `docs/` | One Markdown file per page, grouped by section |
| `docs/includes/` | Snippets reused across pages (disclaimer, severity levels, vulnerability classes) |
| `docs/templates/` | Downloadable templates (Appendix B) |
| `scripts/split_gdoc.py` | One-time tool that split the original Google Doc into pages |
| `.github/` | Issue and PR templates, CODEOWNERS, and CI workflows |

## License

- Text in `docs/` is licensed under [CC BY 4.0](LICENSE-CONTENT).
- Code (scripts, workflows, config) is licensed under the [MIT License](LICENSE).

To cite the playbook, see [CITATION.cff](CITATION.cff).
