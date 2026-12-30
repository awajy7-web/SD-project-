# Group Order Split

## About

Group Order Split helps online shoppers check whether a shared order qualifies, split delivery costs equally and see when an order goes on hold.

## How to use it

1. **Check the order.** Three shoppers have items worth 40, 59 and 21 SAR. In [rules.py](rules.py), `can_create(3, 120)` returns `True` because the group has 2 to 6 people and the total is at least 100 SAR.
2. **Split the delivery fee.** A 12 SAR delivery fee costs each shopper 4 SAR. For the shopper with 40 SAR of items, `person_share(40, 12, 3)` returns `44.0`.
3. **Recheck the total if someone leaves.** If the shopper with 21 SAR of items leaves, the total drops to 99 SAR. `order_status(99)` returns `"on_hold"`. At exactly 100 SAR, the order is `"ready"`.

See the [requirements and examples](docs/requirements.md) and the [user stories and acceptance criteria](docs/problem-and-user-stories.md).

## How to add a change

1. Open an issue and create a personal branch from `main` for that issue. Include your name in the branch name.
2. Check your changes and commit them with a clear message. Open a pull request into `main`, fill in the [original template](.github/pull_request_template.md) and link the issue with `Closes #<issue-number>`.
3. Ask a teammate to review your changes. Address their feedback, then have them approve and merge the pull request. Never merge your own pull request.

## Team

| Team member | Responsibilities |
| --- | --- |
| Taim Awaji | Software design, function contracts, bug fixes and the final release |
| Yazan Al-Mansouri | Problem statement, user stories and acceptance criteria |
| Belal Altaf | Functional requirements, non-functional requirements and README documentation |
| Mohammed Al-Harbi | Test cases, bug reports, testing and retesting |

The workbook also lists Ghassan Khubrany without an assigned role. The [release readiness checklist](RELEASE_CHECKLIST.md) was contributed separately in [pull request #5](https://github.com/awajy7-web/SD-project-/pull/5).

## QA Verification

The QA test suite covers the maximum allowed group size, a group size above the maximum, and totals immediately below and at the 100 SAR minimum.

Run the tests with:

```bash
python -m pytest -q
```

The recorded run completed with 6 passed tests. See `Test_Results.txt` for the test cases and execution result.
