# Birthday Wisher

Sends a "Happy Birthday" email to anyone in `birthdays.csv` whose birthday is today.
It picks one of three letter templates at random and puts the person's name into it.

## ⚠️ About the password in the code

The Gmail app password in `main.py` has been **revoked and no longer works**.
It is left there only as a placeholder. To run the script, use your own Gmail address and app password.

Never commit a working password. Anything you push to GitHub stays in the repo's history, even after you delete it.

## Setup

1. Turn on 2-Step Verification for your Gmail account, then create an app password:
   Google Account → Security → App passwords.
2. In `main.py`, put your email and app password in `my_username` and `my_password`.
   Don't commit them; set them back to placeholders before you push.
3. Fill in `birthdays.csv`:

   ```csv
   name,email,year,month,day
   Ali,ali@example.com,1995,12,6
   ```

4. Write `letter_1.txt`, `letter_2.txt` and `letter_3.txt`. Use `[NAME]` wherever the person's name should appear.
5. Install pandas and run the script:

   ```
   pip install pandas
   python main.py
   ```


