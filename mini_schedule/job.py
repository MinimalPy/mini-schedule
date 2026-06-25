from datetime import datetime, timedelta

class Job:
    def __init__(self, interval):
        self.interval = interval
        self.unit = None
        self.job_func = None
        self.next_run = None

    @property
    def seconds(self):
        self.unit = "seconds"
        return self

    def do(self, func, *args, **kwargs):
        self.job_func = lambda: func(*args, **kwargs)

        self.next_run = (
            datetime.now()
            + timedelta(seconds=self.interval)
        )

        return self

    def should_run(self):
        return datetime.now() >= self.next_run

    def run(self):
        self.job_func()

        self.next_run = (
            datetime.now()
            + timedelta(seconds=self.interval)
        )