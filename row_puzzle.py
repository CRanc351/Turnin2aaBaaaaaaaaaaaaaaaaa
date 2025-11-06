# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 11-02-2025
# Description: Using a recursive formula to solve a puzzle involving a given row of numbers. We're only allowed to
# move left or right a certain number of times depending on the given number. The goal is to get to the right most
# number in the given data set. It would then be convenient to use recursion since we shift either left or right, it can
# check both possibilities in a sort of possibility tree. Returning false or true respectively for each value and solving
# the puzzle (If possible of course.)
def row_puzzle(row: list[int]) -> bool:
    """
    The function actually begins it's Check if the row puzzle is solvable starting from the leftmost square.
     We also later Use both a helper function to manage the recursion and memoization set.
     Input: We expect the given list to have some sort of integers, and that it must be a part of the row parameter.
     Return:
         bool: True if the row puzzle is solvable, False otherwise.
    """
    # The memoization set tracks visited indices to prevent infinite cycles, i.e index positions cannot be visited
    # more than once. If this were possible we would get infinite cycles so it puts a constraint on the
    # number of shifts possible within the given data set.
    # We use a set for O(1) membership checking as requested. We label the visited index positions as visited_indices
    # to keep track of places we've already been within the data. Similar to the example given in Baker's lecture with
    # the fibonacci sequence. If we have to call every single calculation again and again as we progress, the calculation
    # becomes longer and inefficient but memoization allows us to store it as a set and recall the value at a later point.
    # By using a set, we access a hash table which is far more efficient because of it's unique identifiers that match
    # to the data we want to find. We skip the inefficiencies of a list much like memoization and recursion.
    # To this end, we initialize the empty set and the starting index position in the row.
    return _solve_puzzle_recursive(row, 0, set())


def _solve_puzzle_recursive(row: list[int], current_index: int, visited_indices: set) -> bool:
    """
    Helper function that recursively explores moves across given dataset.
    Arg: integers for our given list, current_index and a set for visited_indices to more efficiently access them.
    Returns: Boolean True if the row puzzle is solvable, False otherwise.
    """
    N = len(row)

    # Base Case: True
    # The rightmost square (containing 0) is the goal. This is because that condition makes both of our constraints true.
    # We can't go past the brackets and we can't shift backward and have repeating index positions. Both of which hold
    # true if 0 is the rightmost index value in the dataset.
    if current_index == N - 1:
        return True

    # Base Case: False
    # We check the visited_indices set and if it matches the current_index, this is a condition of failure
    # since we cannot have any repeated indices.
    if current_index in visited_indices:
        return False

    # Second Base Case False condition: If we go off the board
    # if current_index < 0 or current_index >= N:
    #     return False, both conditions mean the index either goes below the initial index value of 0 or goes farther
    # than it's max value.

    # --- Recursive Step Setup ---

    # We can add the index value selected to the set of already visited indices to ensure there are no repeats
    # and make it that much easier to meet one of the conditions of the base case.
    visited_indices.add(current_index)

    # Get the number of jumps from the selected index value in the list.
    jump_value = row[current_index]

    # Recursion steps given the index value

    # Calculate the possible next moves: left_move and right_move.
    # The puzzle allows a move IF the index remains on the board i.e if we don't go past the lower bound 0 or upper N-1.

    # A. We check if we can move left in the data set from the given index set value. This is just a condition to check
    # if the possible left index value is positive or equal to 0. It must meet one of these conditions to stay in the
    # brackets and not go past the lower bound limit of the data set.
    next_left_index = current_index - jump_value
    can_move_left = next_left_index >= 0

    # If a move to the left is legal (not off the board), use recursion to move to the left direction.
    if can_move_left:
        if _solve_puzzle_recursive(row, next_left_index, visited_indices):
            return True

    # Do the same check for the right direction.. Only this time the upper bound N-1 or the index must always be less
    # than N otherwise it would pass the upper bound and go off the board.
    next_right_index = current_index + jump_value
    can_move_right = next_right_index < N

    # If a move to the right is possible, shift in the right direction.
    if can_move_right:
        if _solve_puzzle_recursive(row, next_right_index, visited_indices):
            return True

    #If neither jumps are possible in either direction..

    # If neither the left nor the right move
    # led to the solution, this shift is not possible. But the current index shift could be possible from a different
    # level of recursion. So we remove it from the list of indices that we have already used.
    visited_indices.remove(current_index)

    # If no solution found, return false.
    return False