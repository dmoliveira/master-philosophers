# Master Philosophers

A free philosophy reading guide. Start with one short passage, test an argument
and write down what changed your mind. The library covers 32 thinkers and
includes reading plans, printable worksheets and an Australian book guide.

**[Open the study site](https://dmoliveira.github.io/master-philosophers/)** ·
[First lesson](https://dmoliveira.github.io/master-philosophers/how-to-use-this-site/) ·
[Choose a study route](docs/resources/navigation-map.md)

[![Docs Quality Checks](https://github.com/dmoliveira/master-philosophers/actions/workflows/docs-links.yml/badge.svg)](https://github.com/dmoliveira/master-philosophers/actions/workflows/docs-links.yml)
[![Docs Site Deploy](https://github.com/dmoliveira/master-philosophers/actions/workflows/pages.yml/badge.svg)](https://github.com/dmoliveira/master-philosophers/actions/workflows/pages.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Reading Streak](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/dmoliveira/master-philosophers/main/docs/stats/reading-streak-badge.json)](docs/stats/reading-streak.md)

## Start in 15 minutes

You missed a friend’s birthday dinner. You’ve apologised. They haven’t replied.
**Have you done your part?**

Read [three sentences from Epictetus](docs/how-to-use-this-site.md), test an
objection and write three lines in your notebook. Open the worked examples
when you’re ready to compare notes.

## Choose by goal

| I want to… | Start here | Take away |
|---|---|---|
| Try a topic for a month | [Who gets the last study room?](docs/plan/justice.md) | A rule you can defend using Plato, Rawls and Nussbaum |
| Study regularly | [First week](docs/plan/week-zero-kickoff.md) · [6- and 12-month plans](docs/plan/study-plans.md) | A [weekly checklist](docs/templates/weekly-study-checklist.md) |
| Find a text | [Thinker profiles](docs/authors.md) · [Book guide](docs/books.md) | A passage and a [reading note](docs/reviews/core-book-reviews.md) |
| Practise reasoning | [Logic drills](docs/cheatsheets/logic-drills.md) · [Argument analysis](docs/cheatsheets/argument-analysis-cheat-sheet.md) | An [objection and reply](docs/templates/objection-reply-lab.md) |
| Learn with others | [Audio and video](docs/resources/media-watchlists.md) · [Discussion prompts](docs/resources/discussion-prompt-bank.md) | A question for a 30-minute discussion |

For more, see the [reading order](Influential_Philosophers_Reading_Plan.md),
[worksheet library](docs/template-library.md), [open resources](docs/resources/learning-resources.md)
and [timeline gallery](docs/resources/timeline-gallery.md).

## Visual gallery

<details>
<summary>Seven portraits, from Confucius to Nietzsche</summary>

| Thinker | Portrait |
|---|---|
| Plato | [![Plato bust](https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Plato_Silanion_Musei_Capitolini_MC1377.png/330px-Plato_Silanion_Musei_Capitolini_MC1377.png)](https://en.wikipedia.org/wiki/Plato) |
| Socrates | [![Socrates bust](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/Socrates_Louvre.jpg/330px-Socrates_Louvre.jpg)](https://en.wikipedia.org/wiki/Socrates) |
| Aristotle | [![Aristotle bust](https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Aristotle_Altemps_Inv8575.jpg/330px-Aristotle_Altemps_Inv8575.jpg)](https://en.wikipedia.org/wiki/Aristotle) |
| Confucius | [![Confucius portrait](https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Confucius_Tang_Dynasty.jpg/330px-Confucius_Tang_Dynasty.jpg)](https://en.wikipedia.org/wiki/Confucius) |
| Augustine | [![Saint Augustine](https://upload.wikimedia.org/wikipedia/commons/thumb/e/ea/Saint_Augustine_by_Philippe_de_Champaigne.jpg/330px-Saint_Augustine_by_Philippe_de_Champaigne.jpg)](https://en.wikipedia.org/wiki/Augustine_of_Hippo) |
| Karl Marx | [![Karl Marx portrait](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f3/Karl_Marx_by_John_Jabez_Edwin_Mayall_1875_-_Restored_%26_Adjusted_%283x4_cropped_b%29.png/330px-Karl_Marx_by_John_Jabez_Edwin_Mayall_1875_-_Restored_%26_Adjusted_%283x4_cropped_b%29.png)](https://en.wikipedia.org/wiki/Karl_Marx) |
| Friedrich Nietzsche | [![Nietzsche portrait](https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/Nietzsche187a.jpg/320px-Nietzsche187a.jpg)](https://en.wikipedia.org/wiki/Friedrich_Nietzsche) |

Portraits are hosted on Wikimedia Commons. Select a portrait to open the
thinker’s biography.

</details>

## Contribute

Read the [contributing guide](CONTRIBUTING.md). From the repository root,
with Python, [uv](https://docs.astral.sh/uv/), Node.js with npm and Make installed:

```sh
make docs-serve       # Preview with live reload
make docs-check       # Lint Markdown and check relative links
make docs-site-check  # Build the site strictly into site/
```

GitHub Actions [publishes the site](.github/workflows/pages.yml) from `main`.
See the [Pages guide](docs/plan/github-pages-site-map.md) for navigation and
build details, or the [prototype archive](docs/plan/zensical-migration-readiness-checklist-index.md)
for site migration notes. To update the streak badge in a fork, follow the
[reading streak instructions](docs/stats/reading-streak.md).

## Support this project

The study material is free. [Reader support](docs/support-the-project.md)
helps fund maintenance, new lessons and future open education projects.
[Donate via Stripe](https://buy.stripe.com/8x200i8bSgVe3Vl3g8bfO00)

## License

[MIT](LICENSE)
