# Actual Budget tests

Browser tests for [Actual Budget](https://github.com/actualbudget/actual), an open source budgeting app, written with Python and Playwright. I run the app on my own computer and tested it by hand first.

## The bug I found

The same calculation is rounded differently in the Payment and Deposit fields. `25.50/4` is 6.375, but Payment saves 6.37 and Deposit saves 6.38. The two should cancel each other out, but the balance changes by 0.01.

I reported it to the project: [actualbudget/actual#10240](https://github.com/actualbudget/actual/issues/10240). I found it in version 26.12.0.

## Tests

| File | What it checks |
|---|---|
| `test_login.py` | The login page opens, and a wrong password shows an error |
| `test_rounding.py` | The same calculation as a payment and as a deposit leaves the balance at 0.00 |

`test_rounding.py` is marked with `xfail`, because the bug is known. When the bug is fixed, the test starts passing and the run turns red until the mark is removed.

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

Run the two files separately, with a minute between them:

```bash
python -m pytest test_login.py
python -m pytest test_rounding.py -rx
```

Expected result: 2 passed for the first file, 1 xfailed for the second.

- To watch the browser, add `--headed --slowmo 300`.
- To see the rounding bug as a normal failure, run `python -m pytest test_rounding.py --runxfail`. The balance is 0.01 instead of 0.00.
- The app accepts 500 requests a minute, and opening it in a new browser uses a lot of them. If you run everything at once, a test can get stuck on "Initializing". Wait a minute and run it again.
- The app also limits wrong passwords to 5 in 15 minutes, so `test_login.py` starts failing if you run it many times in a row.
