import datetime
import time

import schedule

i = 1


def job():
    global i
    cur_time = datetime.datetime.now()
    hour, minute = cur_time.strftime("%I:%M").split(':')
    if minute == '00':
        print(f"Запустился {i} раз")
        print('Ку '*int(hour))
        i += 1
        print(datetime.datetime.now())

schedule.every().day.at("00:00").do(job)
schedule.every().day.at("12:00").do(job)
schedule.every().hour.do(job)

while True:
    schedule.run_pending()
    time.sleep(1)