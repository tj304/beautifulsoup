# Milestone 2 — Part 2: API Source Locations

## Source checked

All locations below refer to the original course source, Beautiful Soup **4.13.0**, before the Milestone 2 and 3 changes. Paths are relative to the original `beautifulsoup/` directory. Each location gives the first line of the definition.

The definitions were checked against the original files in `beautifulsoup.zip`. API usage was checked against `Milestone-1/task1.py` through `task8.py` and `apps/m2/task2.py` through `task4.py`.

## API definitions

- **`BeautifulSoup(...)`** — `bs4/__init__.py`, line **209**, `BeautifulSoup.__init__()`.
  Reads the input and builds the HTML/XML tree. Used by all tasks. The constructor accepts the parser name and `parse_only` option.

- **`prettify()`** — `bs4/element.py`, line **2601**, `Tag.prettify()`.
  Returns formatted markup for writing to a file. Used by M1 Tasks 1, 6, and 7.

- **`find_all(...)`** — `bs4/element.py`, line **2715**, `Tag.find_all()`.
  Returns all matching descendants. Used by M1 Tasks 2–7 and M2 Part 1 Tasks 2–4. Examples include `find_all("a")`, `find_all(True)`, and `find_all(id=True)`.

- **`find_parent(...)`** — `bs4/element.py`, line **992**, `PageElement.find_parent()`.
  Finds the nearest matching ancestor. M1 Task 5 uses it to find a link's nearest meaningful container, such as `nav`, `section`, or `article`.

- **`get_text(" ", strip=True)`** — `bs4/element.py`, line **524**, `PageElement.get_text()`.
  Collects descendant text, strips each text fragment, and joins the fragments with spaces. Used by M1 Tasks 2, 5, and 8, and M2 Task 2.

- **`get(key, default)`** — `bs4/element.py`, line **2160**, `Tag.get()`.
  Reads an attribute and returns the default when it is missing. Used by M1 Tasks 2 and 5, and M2 Tasks 2 and 4.

- **`select(...)`** — `bs4/element.py`, line **2799**, `Tag.select()`.
  Selects elements using CSS selectors. M1 Task 8 uses `select("h1, h2, h3, h4, h5, h6")`. It delegates to `CSS.select()` in `bs4/css.py`, line **161**.

- **`tag["class"] = ["test"]`** — `bs4/element.py`, line **2223**, `Tag.__setitem__()`.
  Python calls this method for attribute assignment with brackets. Used by M1 Task 7.

- **Printing a tag** — `bs4/element.py`, line **2298**, `Tag.__repr__()`; `__str__` is assigned to the same method at line **2302**.
  Converts a tag to markup. Invoked by M1 Task 2's formatted output and M1 Task 4's `print(tag)`.

- **`SoupStrainer(...)`** — `bs4/filter.py`, line **345**, `SoupStrainer.__init__()`; the class starts at line **313**.
  Creates parsing rules. Used by all three M2 Part 1 applications.

- **`FeatureNotFound`** — `bs4/exceptions.py`, line **10**.
  Exception class caught by the M2 applications when the requested parser is unavailable.

`BeautifulSoup` inherits from `Tag`, which inherits from `PageElement`. This is why `soup` and tag objects can use methods defined in those classes.

## Task checklist

All tasks create the tree with `BeautifulSoup(...)`.

- **M1 Task 1** — `prettify()`.
- **M1 Task 2** — `find_all("a")`, `get()`, `get_text()`, and tag string conversion.
- **M1 Task 3** — `find_all(True)`; reads `tag.name` and `tag.attrs`.
- **M1 Task 4** — `find_all(id=True)` and tag string conversion. The search uses one API call.
- **M1 Task 5** — `find_all("a")`, `find_parent(...)`, `get()`, and `get_text()`.
- **M1 Task 6** — `find_all("b")`, `tag.name = "blockquote"`, and `prettify()`.
- **M1 Task 7** — `find_all("p")`, `paragraph["class"] = ["test"]`, and `prettify()`.
- **M1 Task 8** — `select(...)` and `get_text()`.
- **M2 Task 2** — `SoupStrainer("a")`, `find_all("a")`, `get()`, and `get_text()`.
- **M2 Task 3** — `SoupStrainer()` and `find_all(True)`.
- **M2 Task 4** — `SoupStrainer(id=True)`, `find_all(id=True)`, and `get()`.

`tag.name` and `tag.attrs` are attributes. Reading them or assigning `tag.name` has no separate API function definition to list. Python standard-library operations such as `Path.open()`, `write_text()`, and `argparse` are outside the Beautiful Soup API.

## How `parse_only` works

In the original `bs4/__init__.py`, line **438** stores `self.parse_only`. During parsing, `BeautifulSoup.handle_starttag()` starts at line **987** and checks the filter at lines **1021–1026**. The rule check is `SoupStrainer.allow_tag_creation()` in `bs4/filter.py`, line **580**.

- **Task 2** keeps matching `<a>` subtrees, then queries for the links to print.
- **Task 3** needs every tag, so its unrestricted strainer offers little opportunity to reduce the tree.
- **Task 4** can retain descendants of an accepted tag even when those descendants lack `id`. The final `find_all(id=True)` selects only tags that themselves have the attribute.

