from __future__ import annotations

from html.parser import HTMLParser
import re


VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


class Element:
    def __init__(self, tag: str, attrs: list[tuple[str, str | None]] | None = None):
        self.tag = tag.lower()
        self.attrs = {key.lower(): value or "" for key, value in (attrs or [])}
        self.children: list[Element | str] = []
        self.parent: Element | None = None

    def get(self, name: str, default: str | None = None) -> str | None:
        return self.attrs.get(name.lower(), default)

    def append(self, child: "Element | str") -> None:
        if isinstance(child, Element):
            child.parent = self
        self.children.append(child)


class HTMLTreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Element("[document]")
        self._stack = [self.root]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        element = Element(tag, attrs)
        self._stack[-1].append(element)
        if element.tag not in VOID_TAGS:
            self._stack.append(element)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._stack[-1].append(Element(tag, attrs))

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        for index in range(len(self._stack) - 1, 0, -1):
            if self._stack[index].tag == tag:
                del self._stack[index:]
                return

    def handle_data(self, data: str) -> None:
        if data:
            self._stack[-1].append(data)


def parse_html(text: str) -> Element:
    parser = HTMLTreeBuilder()
    parser.feed(text)
    parser.close()
    return parser.root


def iter_elements(root: Element, tag: str | None = None):
    tag = tag.lower() if tag else None
    for child in root.children:
        if not isinstance(child, Element):
            continue
        if tag is None or child.tag == tag:
            yield child
        yield from iter_elements(child, tag)


def element_children(root: Element, tag: str | None = None) -> list[Element]:
    tag = tag.lower() if tag else None
    return [
        child
        for child in root.children
        if isinstance(child, Element) and (tag is None or child.tag == tag)
    ]


def class_names(element: Element) -> set[str]:
    return set((element.get("class") or "").split())


def has_class(element: Element, name: str) -> bool:
    return name in class_names(element)


def first(root: Element, tag: str | None = None, predicate=None) -> Element | None:
    for element in iter_elements(root, tag):
        if predicate is None or predicate(element):
            return element
    return None


def by_id(root: Element, element_id: str) -> Element | None:
    return first(root, predicate=lambda element: element.get("id") == element_id)


def text_content(root: Element | str) -> str:
    if isinstance(root, str):
        return root
    return "".join(text_content(child) for child in root.children)


def normalized_text(root: Element | str) -> str:
    return re.sub(r"\s+", " ", text_content(root)).strip()


def find_with_class(root: Element, class_name: str, tag: str | None = None) -> list[Element]:
    return [
        element
        for element in iter_elements(root, tag)
        if has_class(element, class_name)
    ]
