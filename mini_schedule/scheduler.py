from .job import Job

class Scheduler:
    def __init__(self):
        self.jobs = []

    def every(self, interval=1):
        return Job(interval)

    def add_job(self, job):
        self.jobs.append(job)

    def run_pending(self):
        for job in self.jobs:
            if job.should_run():
                job.run()