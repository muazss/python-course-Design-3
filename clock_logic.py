"""Time calculations for the clock."""
def hand_angles(now):
    second = now.second + now.microsecond / 1_000_000
    minute = now.minute + second / 60
    hour = now.hour % 12 + minute / 60
    return hour * 30, minute * 6, second * 6

def date_label(now):
    return now.strftime("%A, %d %B %Y")
