from rules import calculate_points, check_screen_time
def test_calculate_points_completed():
    # Arrange
    completed = True
    streak_days = 3

    # Act
    result = calculate_points(completed, streak_days)

    # Assert
    assert result == 16
#________________________________________________________________________________________________
def test_calculate_points_invalid_input():
        # Arrange
        completed = "yes"
        streak_days = 3

        # Act
        result = calculate_points(completed, streak_days)

        # Assert
        assert result == "Invalid input"
        #__________________________________________________________________________________________
def test_check_screen_time_within_goal():
        # Arrange
        actual = 120
        goal = 180

        # Act
        result = check_screen_time(actual, goal)

        # Assert
        assert result is True
        #________________________________________________________________________________________

def test_check_screen_time_over_goal():
        # Arrange
        actual = 200
        goal = 180

        # Act
        result = check_screen_time(actual, goal)

        # Assert
        assert result is False