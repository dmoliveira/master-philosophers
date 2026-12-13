"""Keep the contributor archive searchable through its index, once."""


def on_page_markdown(markdown, *, page, config, files):
    if page.file.inclusion.is_not_in_nav():
        page.meta.setdefault("search", {}).setdefault("exclude", True)
