import pytest
from count_word_matches import count_word_matches


@pytest.mark.parametrize("text,target,expected", [
    ("The cat sat on the mat", "cat", 1),
    ("Dog dog DOG dOg", "dog", 4),
    ("Hello world", "world", 1),
    ("hello hello HELLO", "hello", 3),
    ("No matches here", "yes", 0),
    ("catcat cat catdog", "cat", 1),
    ("a a a", "a", 3)
])
def test_count_word_matches_normal(text, target, expected):
    assert count_word_matches(text, target) == expected


def test_count_word_matches_empty_txt():
    assert count_word_matches("", "word") == 0
def test_count_word_matches_empty_target():
    assert count_word_matches("canada", "") == 0
def test_count_word_matches_empty_():
    assert count_word_matches("", "") == 0
def test_count_word_matches_kapital():
    assert count_word_matches("Ka VOOOsi   vooo", "vooo") == 1
def test_count_word_matches_single_char():
    assert count_word_matches("x y z", "y") == 1
def test_count_word_matches_Punctuation():
    assert count_word_matches("cat,dog cat", "cat") == 1

def test_count_word_matches_not_text_str_():
    with pytest.raises(TypeError):
        count_word_matches(12345,'b')
def test_count_word_matches_not_target_str_():
    with pytest.raises(TypeError):
        count_word_matches('masoo',23)
def test_count_word_matches_target_None_():
    with pytest.raises(TypeError):
        count_word_matches('masoo is very very good',None)
def test_count_word_matches_text_None_():
    with pytest.raises(TypeError):
        count_word_matches(None,'target is not empty')
def test_count_word_matches_text_ListType_():
    with pytest.raises(TypeError):
        count_word_matches(["hello", "world"],'hello')
def test_count_word_matches_target_ListType_():
    with pytest.raises(TypeError):
        count_word_matches("hello world",["world"])