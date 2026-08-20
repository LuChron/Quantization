class HighScores:
    def __init__(self, scores):
        self.scores = scores

    def personal_best(self):
        return max(self.scores) if self.scores else None

    def personal_top_three(self):
        return self.scores[-1] if self.scores else None

    def personal_top_highest_to_lowest(self):
        return sorted(self.scores, reverse=True)[:3]
