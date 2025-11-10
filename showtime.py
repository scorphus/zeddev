foo = """"""

bar = """ """

qux = """xyz"""

wut = """z"""

puk = """
"""

zew = """qwe
qwe"""

kek = """123

123"""

@pytest.mark.parametrize(
    "foo, bar, expected",
    [
        ("a foo", 4, "new"),
        ("a new foo", 4, "new"),
        ("foo string", 1, "xyz"), # 3
        ("another foo", 2, "123"),
        ("foo yet again", 2, "123"), # 2
        ("some other foo", 3, "456"),
        ("another foo too", 5, "ghi"), # 1
        ("yet another foo", 6, "abc"),
        ("and another foo", 7, "def"),
    ],
)
def test_multiline_strings(foo, bar, expected):
    result = foo + bar + expected
    assert result == foo + bar + expected
