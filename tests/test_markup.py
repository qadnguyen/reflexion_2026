import xml.etree.ElementTree as ET

from reflexion.markup import Markup, esc, h, join


def test_text_and_attributes_are_escaped():
    html = h("p", {"title": '"><script>x</script>', "class_": "a"}, "<script>alert(1)</script>")
    assert "<script>" not in html
    assert 'title="&quot;&gt;&lt;script&gt;x&lt;/script&gt;"' in html
    ET.fromstring(html)  # wohlgeformt


def test_markup_is_not_escaped_twice():
    inner = h("strong", None, "a & b")
    assert h("p", None, inner) == "<p><strong>a &amp; b</strong></p>"


def test_boolean_and_none_attributes():
    assert h("input", {"checked": True, "disabled": False, "value": None}) == "<input checked>"
    assert h("div", {"data_arg": 0}) == '<div data-arg="0"></div>'


def test_join_and_nested_iterables():
    assert join(["a", Markup("<br>")], None, 1) == "a<br>1"
    assert esc("'") == "&#x27;"
