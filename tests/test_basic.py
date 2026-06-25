from datetime import datetime, timedelta
from mini_schedule.scheduler import Scheduler

def test_job_added():
    scheduler = Scheduler()

    def hello():
        pass

    job = scheduler.every(5).seconds
    job.do(hello)

    scheduler.add_job(job)

    assert len(scheduler.jobs) == 1

def test_should_run():
    job = Scheduler().every(1).seconds

    job.next_run = (
        datetime.now()
        - timedelta(seconds=1)
    )

    assert job.should_run() is True