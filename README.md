# Mini-schedule

a minimal implementation of schedule, meant for understanding the basic mechanistic of scheduler.

## Trying it out

min-schedule won't be hosted on PyPI as its not inteded to be used professionally but rather educationally, so in-order to try it out we are just gonna use it in a testing environment.

```python
def test_job_added():
    scheduler = Scheduler()

    def hello():
        pass

    job = scheduler.every(5).seconds
    job.do(hello)

    scheduler.add_job(job)

    assert len(scheduler.jobs) == 1
```

and from the root of the project

```bash
source .venv/bin/activate
python3 -m pytest
```

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a branch
3. Commit your changes
4. Open a pull request

Please ensure your code is tested and follows the project's style(simply minimal).
