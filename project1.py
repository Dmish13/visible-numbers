import sys
import itertools

def count_visible(seq): # counts visible numbers in sequence
    max_seen = 0 # highest seen so far
    count = 0 # count of visible numbers
    for num in seq: # iterate through sequence
        if num > max_seen: # if num is greater than max_seen...
            count += 1 # increment count
            max_seen = num # update max_seen
    return count # return count of visible numbers

def check_visibility(grid, top, bottom, left, right, N): # checks visibility constraints
    # Check columns
    for c in range(N): # for each column
        col = [grid[r][c] for r in range(N)] # get column
        if count_visible(col) != top[c]: # check top visibility
            return False
        if count_visible(col[::-1]) != bottom[c]: # check bottom visibility by reversing col
            return False
    # Check rows
    for r in range(N): # for each row
        row = grid[r] # get row
        if count_visible(row) != left[r]: # check left visibility
            return False
        if count_visible(row[::-1]) != right[r]: # check right visibility by reversing row
            return False
    return True

def solve(N, top, bottom, left, right): # solver function
    nums = list(range(1, N+1)) # makes a list of numbers 1 to N inclusive
    all_rows = list(itertools.permutations(nums)) # permutations of nums for all rows possible
    # Backtracking to build the grid
    def backtrack(grid, used_cols): # grid is current grid, used_cols tracks numbers used in each column
        r = len(grid) # current row index
        if r == N: # if grid is complete...
            if check_visibility(grid, top, bottom, left, right, N): # check visibility constraints
                for row in grid: # for each row in grid...
                    print(' '.join(map(str, row))) # print row mapping numbers to strings joined with spaces
                return True # solution found
            return False # no solution
        for row in all_rows: # for each possible row...
            # Check columns for duplicates
            if all(row[c] not in used_cols[c] for c in range(N)): # if no duplicates in columns...
                for c in range(N): # for each column...
                    used_cols[c].add(row[c]) # add number to used set for column c
                if backtrack(grid + [row], used_cols): # recurse with new row added to grid
                    return True 
                for c in range(N): # remove numbers from used sets
                    used_cols[c].remove(row[c])
        return False # no solution found in path
    used_cols = [set() for _ in range(N)] # initialize used columns sets
    backtrack([], used_cols) # start backtracking with empty grid and empty sets

input_lines = sys.stdin.read().splitlines() # reads input and splits into lines
N = int(input_lines[0]) # first line is N
top = list(map(int, input_lines[1].split())) # second line is top visibility
bottom = list(map(int, input_lines[2].split())) # third line is bottom visibility
left = list(map(int, input_lines[3].split())) # fourth line is left visibility
right = list(map(int, input_lines[4].split())) # fifth line is right visibility
solve(N, top, bottom, left, right) # calls solve function to output solution


