# GitHub Pages guide

[Master Philosophers](https://dmoliveira.github.io/master-philosophers/) is a
MkDocs Material site. The [homepage](../index.md) is `docs/index.md`.
The [repository README](https://github.com/dmoliveira/master-philosophers#readme)
is the shorter introduction for visitors on GitHub.

## Preview a change

Install Python 3, [uv](https://docs.astral.sh/uv/), Node.js with npm and Make.
Run these commands from the repository root. The first run downloads the tools.

```sh
make docs-serve
```

Open the local URL printed by MkDocs. Edit a page, save and check the live
preview. Stop the server with Ctrl+C before building a clean copy.

```sh
make docs-check
make docs-site-check
```

The first command lints Markdown and checks repository links. The second builds
`site/` with the same MkDocs and Material versions as Pages. Missing navigation
entries, broken page links and missing heading anchors cause the strict build
to fail. The build also checks links in the generated HTML under the Pages
project path, including the navigation, scripts and images. The generated
directory is ignored by Git.

## Where a page belongs

The [navigation configuration](https://github.com/dmoliveira/master-philosophers/blob/main/mkdocs.yml)
sets the desktop tabs and mobile menu. The first page in each section opens
when a reader selects its tab.

- [Start here](../how-to-use-this-site.md): first lesson, first week and routes by goal.
- [Study paths](study-plans.md): schedules, topic guides and weekly habits.
- [Library](../authors.md): thinkers, books, timelines and outside resources.
- [Practice](../cheatsheets/argument-analysis-cheat-sheet.md): drills, prompts and worksheets.
- [Project](../contributing.md): contributions, support, releases and maintenance.

Add a new page to `nav` and link it from a related page. The exception is the
[prototype archive](zensical-migration-readiness-checklist-index.md): link new
prototype documents there. The `not_in_nav` patterns keep them published at
their own URLs without listing each one in the reader menu. The search hook
indexes the archive through its index page so a search for “template” finds
study materials first.

## Links that work on GitHub and Pages

- Use relative `.md` links, for example `[Book guide](../books.md)` from a page in `docs/plan/`. MkDocs writes the correct directory URL under `/master-philosophers/`.
- Give a specific next step in the text. Keep it useful when scripts are off.
- Check deep links after renaming a heading. Prefer simple headings for links used in both GitHub and MkDocs.
- Keep images in `docs/assets/` and give meaningful images descriptive alternative text.

## Publishing

In **Settings → Pages**, the source for this project is **GitHub Actions**.
The [quality checks](https://github.com/dmoliveira/master-philosophers/actions/workflows/docs-links.yml)
include a strict preview build for documentation pull requests.
The [Pages workflow](https://github.com/dmoliveira/master-philosophers/actions/workflows/pages.yml)
builds and deploys on pushes to `main` or a manual run. It uploads `site/` as
the Pages artifact; no generated files need to be committed.

After a deploy, follow the [first lesson](../how-to-use-this-site.md) to a
[thinker profile](../authors.md#epictetus). Check search, the mobile menu,
light and dark themes, and the [printable sheet](../cheatsheets/one-page-study-sheet.md).
