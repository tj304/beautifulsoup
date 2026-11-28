# Milestone 4 — Iterable BeautifulSoup

## Technical brief

`BeautifulSoup(...)` creates the usual parsed document. A `for` loop now visits every node below the document root in depth-first document order. Each parent appears before its children. The loop includes tags, text, comments, and document type declarations. An empty document yields zero nodes.

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup("<p>Hello <b>world</b></p>", "html.parser")
for node in soup:
    print(node)
```

This visits the `<p>` tag, the text `Hello `, the `<b>` tag, and the text `world`. A printed tag includes its markup and children because that is how a `Tag` converts to a string.

## Design

`BeautifulSoup.__iter__()` in `bs4/__init__.py` returns the existing `Tag.descendants` generator. It follows the tree's `next_element` links and yields nodes on demand, with no extra list of nodes. Each loop gets its own iterator. Beautiful Soup still builds the tree in memory before iteration begins.

The change applies to the document object. Ordinary tags still support direct-child iteration, and `soup.children` still provides direct children of the document. `len(soup)` also continues to count direct children.

## Tests and application

The five tests cover empty documents, nested tags and text in order, comments and document type declarations, independent iterators, and on-demand traversal.

Run from the repository root in PowerShell using the project environment.

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python -m pytest bs4/tests/test_soup_iteration.py -vv
& $python -m apps.m4.iterate_soup sample.html
& $python -m apps.m4.iterate_soup sample.xml -o results/nodes.txt
```

The application writes one line per node to a UTF-8 text file, using `<input-stem>_nodes.txt` beside the input by default. Use `-o` to choose the output path. It writes each node as it is visited and reports the node count and output path in the terminal. Tags are represented by their names, and child nodes have their own lines.
