# Instructions for Copilot

- This is a small Python service that calculates the delivery dates shown on our customers' tracking page.
- Transit times per destination country are in `transit_times.py`. Delivery dates are calculated in `delivery.py`.
- Run the tests with `pip install -r requirements.txt`, then `pytest -q`.
- When you fix a bug, add a test that would have caught it.
- Keep changes small, and explain the cause of the bug in the pull request description.
