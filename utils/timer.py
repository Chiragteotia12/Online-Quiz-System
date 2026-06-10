class QuizTimer:
    def __init__(self, time_left):
        self.time_left = time_left

    def decrease(self):
        if self.time_left > 0:
            self.time_left -= 1

    def get_time(self):
        return self.time_left