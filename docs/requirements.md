# Group Order Split requirements

These rules cover Scenario B in section 1.2 of the RP05 workbook. All amounts are in Saudi riyals (SAR). The examples use the functions in [rules.py](../rules.py).

## Functional requirements

### FR1. Check whether a group can place an order

`can_create(people, total_sar)` accepts an order when the group has 2 to 6 shoppers, inclusive, and the total is at least 100 SAR. It rejects the order if either condition fails.

```pycon
>>> from rules import can_create
>>> can_create(1, 100)
False
>>> can_create(2, 100)
True
>>> can_create(6, 100)
True
>>> can_create(7, 100)
False
>>> can_create(2, 99)
False

```

### FR2. Calculate one shopper's payment

`person_share(items_sar, delivery_sar, people)` adds the shopper's own item cost to an equal share of the delivery fee. Only the delivery fee is split. With three shoppers and a 12 SAR fee, each pays 4 SAR for delivery.

```pycon
>>> from rules import person_share
>>> person_share(40, 12, 3)
44.0
>>> person_share(59, 12, 3)
63.0

```

### FR3. Check the order after someone leaves

`order_status(total_sar)` uses the remaining order total. It returns `"on_hold"` below 100 SAR and `"ready"` at or above 100 SAR.

```pycon
>>> from rules import order_status
>>> order_status(99)
'on_hold'
>>> order_status(100)
'ready'
>>> order_status(101)
'ready'

```

## Non-functional requirements

| ID | Requirement | How to check it |
| --- | --- | --- |
| NFR1 | Each rule must return within 1 second for valid integer inputs on the team's test computer. | Measure each call with `time.perf_counter()`. Exclude setup and imports. The slowest call must take at most 1 second. |
| NFR2 | Each rule must return the same result for the same valid inputs in 100 out of 100 calls. | Repeat each example 100 times with unchanged arguments. Compare every return value with the expected result above. |

## Checking the examples

Run `python -m doctest -v docs/requirements.md` from the repository root to check the sample outputs. Check timing and repeatability separately using the procedure in the table.
