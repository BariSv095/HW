import unittest

# adding a comment
def count_occurrences(text, sub, case_sensitive=True):
    if not case_sensitive:
        text = text.lower()
        sub = sub.lower()

    if isinstance(text,int):
        text = str(text)

    if isinstance(sub, int):
        sub = str(sub)

    return text.count(sub)


class TestCountOccurrences(unittest.TestCase):

    def test_one_letter_count(self):
        self.assertEqual(count_occurrences("Cucumber", "c"), 1)
        self.assertEqual(count_occurrences("Cucumber", "C"), 1)
        self.assertEqual(count_occurrences("Cucumber", "x"), 0)
        self.assertEqual(count_occurrences("Cucumber", "c", False), 2)
        self.assertEqual(count_occurrences("Cucumber", "C", False), 2)
        self.assertEqual(count_occurrences("Cucumber", "x", False), 0)


    def test_substring_count(self):
        self.assertEqual(count_occurrences("Cucumber", "cu"), 1)
        self.assertEqual(count_occurrences("Cucumber", "CU"), 0)
        self.assertEqual(count_occurrences("Cucumber", "re"), 0)
        self.assertEqual(count_occurrences("Cucumber", "cu", False), 2)
        self.assertEqual(count_occurrences("Cucumber", "Cu", False), 2)
        self.assertEqual(count_occurrences("Cucumber", "CU", False), 2)


    def test_empty_substring(self):
        self.assertEqual(count_occurrences("Cucumber", ""), 9)
        self.assertEqual(count_occurrences("Cucumber", "", False), 9)

    def test_int_in_string(self):
        self.assertEqual(count_occurrences("The boy was 5 years old", "5"), 1)
        self.assertEqual(count_occurrences("60224012", "2"), 3)
        self.assertEqual(count_occurrences("60224012", "12"), 1)






