distance_mi = 10
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = True

# 1. Check for falsy values (Rule 15)
if not distance_mi:
    print(False)

# 2. Check for 1 mile or less (Rules 16 & 17)
elif distance_mi <= 1:
    if not is_raining:
        print(True)
    else:
        print(False)

# 3. Check for 1 (excluded) to 6 (included) miles (Rules 18, 19, & 20)
elif 1 < distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)

# 4. Check for greater than 6 miles (Rules 21, 22, & 23)
elif distance_mi > 6:
    if has_car or has_ride_share_app:
        print(True)
    else:
        print(False)