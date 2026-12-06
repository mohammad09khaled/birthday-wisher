import datetime as dt
import pandas
import smtplib
import random

my_username = "mohammad90khaled@gmail.com"
my_password = "tqdghqssilzbghif"

today = (dt.datetime.now().month,dt.datetime.now().day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {
    (data_row["month"],data_row["day"]):data_row for (index,data_row) in data.iterrows()
}

if today in birthdays_dict:
    Birthday_person = birthdays_dict[today]
    file_path = f"letter_{random.randint(1,3)}.txt"
    with (open(file_path) as f):
        contents = f.read()
        contents = contents.replace("[NAME]",Birthday_person["name"])

        with smtplib.SMTP("smtp.gmail.com",587) as connection:
            connection.starttls()
            connection.login(my_username,my_password)
            connection.sendmail(from_addr=my_username,
                                to_addrs=Birthday_person["email"],
                                msg = f"subject:Happy Birthday!\n\n {contents}")
