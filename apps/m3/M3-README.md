# Milestone 3 — SoupReplacer Technical Brief

This brief advises the Beautiful Soup team on the two SoupReplacer interfaces.

## Recommendation

Use the Milestone 3 transformer interface for general transformations, and keep the Milestone 2 interface as a shortcut for simple renaming. Both use the same parsing code, so existing applications can keep their original calls.

The main benefit is flexibility. Changes happen during parsing, which avoids a separate pass to make those changes. Actual speed depends on the document and the callback functions.

## Milestone 2 and Milestone 3

Milestone 2 takes two tag names. This example changes every `<b>` to `<blockquote>`.

```python
SoupReplacer("b", "blockquote")
```

Milestone 3 takes functions. Each function receives the current `Tag` object and can use its name and attributes to decide what to do.

- `name_xformer(tag)` returns a new tag name.
- `attrs_xformer(tag)` returns the complete new attribute mapping.
- `xformer(tag)` modifies the tag directly. Its return value is ignored.

For example, the same renaming rule can be written as a function.

```python
def rename_b(tag):
    return "blockquote" if tag.name == "b" else tag.name

replacer = SoupReplacer(name_xformer=rename_b)
soup = BeautifulSoup(html_doc, "html.parser", replacer=replacer)
```

The function interface also supports changing or deleting attributes, including M1 Task 7. The trade-off is that user functions can raise exceptions or return invalid values. The implementation checks that callbacks are callable and validates the name and attribute results.

## Main design decisions

1. **Run at the start tag.** The parser creates a tag and calls `transform()` before processing its contents. At this point, `tag.contents` is `[]`. Rules can use the name and attributes, but the full child tree is still unavailable. Callbacks should avoid inserting or removing tree nodes while parsing is in progress.

2. **Use a fixed callback order.** The order is name, attributes, then direct modification. Later callbacks see earlier changes.

3. **Remember the source name.** If `<b>` becomes `<blockquote>`, the parser still reports `</b>`. Saving the original name lets the parser close the correct node. Empty-element behavior also follows the source tag.

4. **Normalize returned attributes.** HTML `class="test highlighted"` becomes `["test", "highlighted"]`, matching ordinary parsing. To preserve other attributes, an attribute callback should copy `tag.attrs` before making changes.

5. **Keep configuration clear.** A replacement pair and callbacks cannot be mixed in one instance. When combined with `parse_only`, callbacks run first, so filtering sees the transformed name and attributes.

Use `html.parser` or lxml for this feature. The html5lib builder uses a different tree-building path, and the constructor warns that it will ignore the replacer.

## Implementation and Task 7

- `bs4/filter.py` defines `SoupReplacer` and runs the callbacks in `transform()`.
- `bs4/__init__.py` calls the replacer during start-tag processing and matches closing tags by source name.
- `apps/m3/task7_soup_replacer.py` uses `attrs_xformer` to set every `<p>` tag's class to `test`, preserving other attributes, then writes the result to a file.

The application's final `find_all("p")` checks the result. Attribute changes have already happened during parsing.

## Tests and running

`bs4/tests/test_replacer.py` contains six new M3 test functions covering name changes, attribute changes, direct modification, callback order, correct closing tags, and invalid configurations. The closing-tag test runs with both `html.parser` and lxml when lxml is installed. Together with the two M2 tests, this gives **9 test cases** when both parsers are available.

Run from the repository root in PowerShell using the project environment.

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python -m pytest bs4/tests/test_replacer.py -vv
& $python apps/m3/task7_soup_replacer.py sample.html
```

The application creates `sample_task7.html`. Use `-o result.html` to choose a different output file.
