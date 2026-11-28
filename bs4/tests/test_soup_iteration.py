import pytest
from bs4 import BeautifulSoup
from bs4.element import Comment, Doctype, NavigableString, Tag


def test_empty_soup_has_no_nodes():
    soup = BeautifulSoup("", "html.parser")

    with pytest.raises(StopIteration):
        next(iter(soup))


def test_iterates_nested_tags_and_text_in_document_order():
    soup = BeautifulSoup("<div>before<b>inside</b>after</div><p>next</p>", "html.parser")

    visited = [
        (type(node), node.name if isinstance(node, Tag) else str(node))
        for node in soup
    ]
    assert visited == [
        (Tag, "div"),
        (NavigableString, "before"),
        (Tag, "b"),
        (NavigableString, "inside"),
        (NavigableString, "after"),
        (Tag, "p"),
        (NavigableString, "next"),
    ]
    assert list(soup.div) == ["before", soup.div.b, "after"]


def test_includes_doctype_and_comments():
    soup = BeautifulSoup("<!DOCTYPE html><!--outside--><p><!--inside-->text</p>", "html.parser")
    doctype, outer_comment, paragraph, inner_comment, text = soup

    assert isinstance(doctype, Doctype)
    assert str(doctype) == "html"
    assert isinstance(outer_comment, Comment)
    assert str(outer_comment) == "outside"
    assert paragraph is soup.p
    assert isinstance(inner_comment, Comment)
    assert str(inner_comment) == "inside"
    assert text is soup.p.contents[1]


def test_iterators_have_independent_positions():
    soup = BeautifulSoup("<p>text</p>", "html.parser")
    first = iter(soup)
    second = iter(soup)

    assert next(first) is soup.p
    assert next(first) is soup.p.string
    assert next(second) is soup.p
    with pytest.raises(StopIteration):
        next(first)
    assert next(second) is soup.p.string
    assert next(iter(soup)) is soup.p


def test_iteration_requests_nodes_one_at_a_time(monkeypatch):
    soup = BeautifulSoup("<p>first</p><p>second</p>", "html.parser")
    first_tag = soup.p
    first_text = first_tag.string
    original_descendants = Tag.descendants
    visited = 0

    def track_descendants(tag):
        nonlocal visited
        for node in original_descendants.__get__(tag, type(tag)):
            visited += 1
            yield node

    monkeypatch.setattr(Tag, "descendants", property(track_descendants))
    iterator = iter(soup)

    assert visited == 0
    assert next(iterator) is first_tag
    assert visited == 1
    assert next(iterator) is first_text
    assert visited == 2
