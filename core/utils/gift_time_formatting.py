from datetime import datetime, timedelta

def format_listing_time(listing_time):
    listing_str = str(listing_time)
    lst_date, lst_time = listing_str.split('T')

    lst_time = lst_time.split('.')[0]
    lst_time = [int(x) for x in lst_time.split(':')]
    lst_date = [int(x) for x in lst_date.split('-')]

    dt = datetime(lst_date[0], lst_date[1], lst_date[2],
                  lst_time[0], lst_time[1], lst_time[2])
    lst_new_time = dt + timedelta(hours=3)

    return lst_new_time.strftime("%d.%m.%Y %H:%M:%S")