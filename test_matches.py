import unittest
from BT03 import determine_winner

class TestDetermineWinner(unittest.TestCase):
    def test_team_a_wins(self):
        match = {"match_id": "M01", "team_a": "T1", "team_b": "GenG",
                 "score_a": 2, "score_b": 0, "status": "Completed"}
        self.assertEqual(determine_winner(match), "T1")

    def test_team_b_wins(self):
        match = {"match_id": "M02", "team_a": "JDG", "team_b": "BLG",
                 "score_a": 0, "score_b": 3, "status": "Completed"}
        self.assertEqual(determine_winner(match), "BLG")

    def test_draw(self):
        match = {"match_id": "M03", "team_a": "G2", "team_b": "FNC",
                 "score_a": 1, "score_b": 1, "status": "Completed"}
        self.assertEqual(determine_winner(match), "Draw")

    def test_pending_match(self):
        match = {"match_id": "M04", "team_a": "Cloud9", "team_b": "100T",
                 "score_a": 0, "score_b": 0, "status": "Pending"}
        self.assertEqual(determine_winner(match), "Not Started")

    def test_zero_zero_completed(self):
        match = {"match_id": "M05", "team_a": "TSM", "team_b": "EG",
                 "score_a": 0, "score_b": 0, "status": "Completed"}
        self.assertEqual(determine_winner(match), "Draw")

if __name__ == "__main__":
    unittest.main()