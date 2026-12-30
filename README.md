# Group Order Split

## About

Group Order Split helps online shoppers form valid group orders, share delivery costs equally, and put orders on hold if the total drops below 100 SAR.

## How to use it

1. Check the number of people and order total using `can_create(people, total_sar)` in `rules.py`; an order needs 2–6 people and at least 100 SAR.
2. Calculate each person's payment using `person_share(items_sar, delivery_sar, people)`; for example, 40 SAR in items plus 12 SAR delivery shared among 3 people costs 44 SAR.
3. If someone leaves, check the new total with `order_status(total_sar)`; totals below 100 SAR are on hold, and totals of 100 SAR or more are ready.

## How to add a change

1. Create an issue and a personal branch from the issue; make and commit the change with a clear message.
2. Open a pull request into `main`, complete the pull request template, and request a teammate's review.
3. Have a teammate review and approve the pull request and merge it; never merge your own pull request.

## Team

Assigned project responsibilities:

- تيم عواجي — Design: modules, function contract, and bug fix
- يزن المنصوري — Problem statement, user stories, and acceptance criteria
- بلال الطف — Requirements and documentation (README)
- محمد الحربي — Testing: test cases, bug detection, and re-test

Other listed member:

- غسان خبراني — Unable to participate (reported excuse); no tasks assigned.

## QA Verification

The QA test suite covers the maximum allowed group size, a group size above the maximum, and totals immediately below and at the 100 SAR minimum.

Run the tests with:

```bash
python -m pytest -q
```

The recorded run completed with 6 passed tests. See `Test_Results.txt` for the test cases and execution result.
