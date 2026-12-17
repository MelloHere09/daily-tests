# Daily tests

One small test-writing exercise a day, in Python with pytest and Hypothesis. Each one takes 5 to 15 minutes.

The exercises go from basic to harder. Days 1 to 14 are example tests and boundaries. Then come property-based tests, writing my own small functions and testing them, breaking my own code on purpose to check the tests catch it, writing specs first, differential tests, and finding and fixing flaky tests.

Every day is a folder in [`days/`](days/). Each test file starts with that day's prompt, so you can see what was asked next to what I wrote. [`example/`](example/) shows what a finished day looks like.

```bash
bash today.sh   # start today's exercise (opens the file)
uv run pytest   # run every day's tests
bash done.sh    # check today's tests pass, then commit and push
```

All 60 prompts are in [`prompts.txt`](prompts.txt). CI runs every test on each push.
