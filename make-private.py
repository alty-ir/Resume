#!/usr/bin/env python3
"""Write private/*.html: the tracked resumes plus the details in private.json."""
import json
import pathlib

root = pathlib.Path(__file__).resolve().parent
details = json.loads((root / "private.json").read_text())
phone = '<a href="tel:{phone_href}">{phone}</a>'.format(**details)
(root / "private").mkdir(exist_ok=True)

for source in sorted(root.glob("ali-tabeshpour-*.html")):
    html = source.read_text()
    for marker, value in (
        ("<!-- private:phone -->", phone),
        ('<span class="location">Italy</span>', '<span class="location">%s</span>' % details["location"]),
    ):
        if html.count(marker) != 1:
            raise SystemExit("%s: expected exactly one %s" % (source.name, marker))
        html = html.replace(marker, value)
    (root / "private" / source.name).write_text(html)
    print("private/" + source.name)
