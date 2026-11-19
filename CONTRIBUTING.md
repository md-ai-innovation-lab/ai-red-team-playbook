# Contributing

Thanks for helping improve the playbook. This guide covers how pages are organized, the
writing style, and how changes get reviewed.

## Ways to contribute

- **Report an error**: open an issue with the *Report an error* template.
- **Suggest a probe**: open an issue with the *Suggest a probe* template.
- **Edit a page**: use the pencil icon on any page of the site, or open a pull request.

## Where things go

- Each page is one Markdown file under `docs/`, in the folder for its section.
- Page order and grouping are set by `nav` in `mkdocs.yml`, not by file names. A new page
  must be added to `nav`, or the strict build fails.
- Text that appears on more than one page goes in `docs/includes/` and is pulled in with
  `--8<-- "file-name.md"`. Edit the snippet, not the copies.
- Images go in `docs/assets/images/<page-or-topic>/`.
- Downloadable templates go in `docs/templates/` and are linked from
  `docs/appendix/b-templates.md`.

## Style guide

- Write for agency staff who may be new to AI. Prefer plain language and short sentences.
- Use "you" for the reader. Use active voice.
- Spell out an acronym the first time it appears on a page.
- Use sentence case for headings ("Severity assessment", not "Severity Assessment"), except
  for proper nouns. Page titles in `nav` may use title case.
- Use American spelling, except for established terms already used across the playbook
  (for example, "threat modelling").
- Don't state policy. Describe recommended practice and link to the official source.
- Never include real constituent data, credentials, or unredacted findings in examples. Use
  synthetic data.

### Heading rules

- Each page has exactly one `#` heading, on the first line (after any front matter). It is
  the page title.
- Use `##` for sections and `###` for subsections. Don't skip levels, and don't go deeper
  than `####`.
- Don't end headings with punctuation, except a question mark when the heading is a
  question.
- Keep headings unique within a page, so their anchor links are stable.

### Footnotes

Use footnotes for sources and citations. Name them after the source, not with numbers, so
they stay unique when text moves between pages:

```markdown
Agencies must keep an inventory of their AI systems.[^md-eo-2024-ai]

[^md-eo-2024-ai]: Maryland Executive Order 01.01.2024.02.
```

- Use lowercase words joined by hyphens: `[^source-year-topic]`.
- Put all footnote definitions at the bottom of the page, in the order they are first used.
- A footnote must be defined on the page that uses it. Footnotes don't carry across pages.

### Admonitions

- `!!! note` for context the reader should know.
- `!!! warning` for things that can cause harm if missed.
- `!!! info "Stub"` marks a placeholder page. Remove it when you add the content.

### Draft pages

Pages that haven't been reviewed have `status: draft` in their front matter and a
`!!! warning "Draft"` box. Remove both once the page is reviewed and approved.

## Pull request process

1. Create a branch from `main` (`docs/<short-description>` or `fix/<short-description>`).
2. Make your change and preview it with `mkdocs serve`.
3. Run the same checks as CI:

    ```bash
    mkdocs build --strict
    npx markdownlint-cli2 "**/*.md"
    ```

4. Open a pull request and fill in the template. CODEOWNERS for the section you changed are
   requested as reviewers automatically.
5. After approval, squash-merge. The site redeploys from `main` automatically.
6. Add a line to `CHANGELOG.md` under *Unreleased* for any change a reader would notice.
