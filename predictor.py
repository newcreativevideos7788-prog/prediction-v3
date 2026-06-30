import random
import statistics


class PredictionEngine:

    def __init__(self):
        self.history = []

    def update(self, number):

        try:
            self.history.append(int(number))

            if len(self.history) > 50:
                self.history.pop(0)

        except:
            pass

    def predict(self, period):

        if len(self.history) < 10:
            return random.choice(["BIG", "SMALL"])

        recent = self.history[-10:]

        big = len([x for x in recent if x >= 5])
        small = len(recent) - big

        avg = statistics.mean(recent)

        digit_sum = sum(int(x) for x in str(period))

        score = avg + digit_sum

        if big > small:
            score -= 2

        elif small > big:
            score += 2

        if score >= 10:
            return "BIG"

        return "SMALL"
