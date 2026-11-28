
#!/usr/bin/env python3
"""Merge iFiction story records without duplicating IFIDs."""

import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "http://babel.ifarchive.org/protocol/iFiction/"
ET.register_namespace("", NS)

def stories(root):
    return root.findall(f"{{{NS}}}story")

def identifiers(story):
    return {
        node.text.strip()
        for node in story.findall(f"./{{{NS}}}identification/{{{NS}}}ifid")
        if node.text and node.text.strip()
    }

catalogue = Path.home() / "Documents/Games/babel.ifiction"
tree = ET.parse(catalogue)
root = tree.getroot()

if root.tag != f"{{{NS}}}ifindex":
    sys.exit("Unexpected iFiction catalogue format")

known = set().union(*(identifiers(s) for s in stories(root)))
added = 0

for filename in sys.argv[1:]:
    incoming = ET.parse(filename)
    for story in stories(incoming.getroot()):
        ids = identifiers(story)
        if not ids or ids & known:
            continue
        root.append(story)
        known.update(ids)
        added += 1

if added:
    backup = catalogue.with_suffix(".ifiction.bak")
    shutil.copy2(catalogue, backup)
    tree.write(catalogue, encoding="utf-8",
               xml_declaration=True)
    print(f"Added {added} records; backup: {backup}")
else:
    print("No new records to add")
