import re


def slugify(text):
    # TODO: handle unicode characters
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def chunk(items, size):
    # FIXME: size=0 loops forever
    return [items[i : i + size] for i in range(0, len(items), size)]
