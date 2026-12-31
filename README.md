# Actual Budget tests

Browser tests for [Actual Budget](https://github.com/actualbudget/actual), an open source budgeting app, written with Python and Playwright. I run the app on my own computer and tested it by hand first.

## The bugs I reported

### Payment and Deposit round differently

The same calculation is rounded differently in the Payment and Deposit fields. `25.50/4` is 6.375, but Payment saves 6.37 and Deposit saves 6.38. The two should cancel each other out, but the balance changes by 0.01.

I reported it to the project: [actualbudget/actual#10240](https://github.com/actualbudget/actual/issues/10240). It happens in version 26.12.0.

### Unsplitting a payment loses its amount

I split a payment of 100.00, left both new rows at 0.00 and merged it back with "Unsplit". The 100.00 payment is gone, and two transactions of 0.00 are left.

I reported it to the project: [actualbudget/actual#10253](https://github.com/actualbudget/actual/issues/10253). It happens in version 26.12.0.

## Tests

| File | What it checks |
|---|---|
| `test_login.py` | The login page opens, and a wrong password shows an error |
| `test_rounding.py` | The same calculation as a payment and as a deposit leaves the balance at 0.00 |
| `test_unsplit.py` | A payment that is split and merged back keeps its 100.00 |

`test_rounding.py` and `test_unsplit.py` are marked with `xfail`, because the bugs are known. When a bug is fixed, its test starts passing and the run turns red until the mark is removed.

## Run the tests

You need Python and Node.js. Start the app:

```bash
npm install --location=global @actual-app/sync-server@26.12.0
actual-server
```

Open http://localhost:5006 once and set a password. The login tests need a server that already has one.

Keep the app running and open a second terminal in this folder:

```bash
python -m pip install pytest-playwright
python -m playwright install chromium
```

Run the files separately, with a minute between them:

```bash
python -m pytest test_login.py
python -m pytest test_rounding.py -rx
python -m pytest test_unsplit.py -rx
```

Expected result: 2 passed for the first file, 1 xfailed for each of the other two.

Every test saves what it sees at the end as a picture in the `screenshots` folder, also when it fails. The next run overwrites it.

- To watch the browser, add `--headed --slowmo 300`.
- To see the rounding bug as a normal failure, run `python -m pytest test_rounding.py --runxfail`. The balance is 0.01 instead of 0.00.
- To see the unsplit bug as a normal failure, run `python -m pytest test_unsplit.py --runxfail`. It finds 0.00 and 0.00 instead of 100.00.
- The app accepts 500 requests a minute, and opening it in a new browser uses a lot of them. If you run everything at once, a test can get stuck on "Initializing". Wait a minute and run it again.
- The app also limits wrong passwords to 5 in 15 minutes, so `test_login.py` starts failing if you run it many times in a row.
