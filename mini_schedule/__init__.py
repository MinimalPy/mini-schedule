from .scheduler import Scheduler

_scheduler = Scheduler()


def every(interval=1):
    job = _scheduler.every(interval)

    original_do = job.do

    def do_and_register(*args, **kwargs):
        original_do(*args, **kwargs)
        _scheduler.add_job(job)
        return job

    job.do = do_and_register

    return job


def run_pending():
    _scheduler.run_pending()