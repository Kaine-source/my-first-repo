from fun import random_joke, JOKES


def test_random_joke_is_from_list():
    assert random_joke() in JOKES
