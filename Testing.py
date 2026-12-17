import csv
import unittest
from unittest import case
from main import ChordIdentifier
class TestFunctionality(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.chord = ChordIdentifier()
        cls.test_cases = cls.load_test_cases()
    
    def setUp(self):
        self.chord = ChordIdentifier()

    @classmethod
    def load_test_cases(cls):

        test_cases = []
        with open("100_chord_note_tests.csv", "r") as file:
                reader = csv.reader(file)
                next(reader)
        
                for row in reader:
                    qualities = cls.chord.normalize_chord_quality(list(filter(None, row[3:-2])))
                    intervals = cls.chord.separate_intervals(row[2].replace(" ", ""))
                    test_cases.append((row[0].replace(" ", ""), row[1], intervals, qualities))
        return test_cases
    
    def test_identifyChord(self):
        for case in self.test_cases:
            with self.subTest(chord=case[0]):

                chord = case[0]
                actual = case[3]

                test_chord = self.chord.norm_inp_str(case[0])
                expected = self.chord.identify_chord(test_chord)[0][1]

                self.assertIn(actual, expected)
