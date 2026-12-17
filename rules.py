
def calculate_points(completed, streak_days):
    if type(completed) != bool or type(streak_days) != int or streak_days < 0:
        return "Invalid input"

    if completed:
        return 10 + (streak_days * 2)
    else:
        return 0


def check_screen_time(actual, goal):
    if actual <= goal:
        return True
    else:
        return False
