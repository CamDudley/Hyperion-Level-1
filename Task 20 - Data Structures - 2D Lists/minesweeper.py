def minesweeper(minefield):
    rows = len(minefield)
    cols = len(minefield[0])

    compass = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    def bounds(r,c):

        row_check = r >= 0 and r < rows

        col_check = c >= 0 and c < cols

        return row_check and col_check

    grid = []

    # make the grid with empty strings
    for _ in range(rows):  
        row = []  
        for _ in range(cols):  
            row.append('')  
        grid.append(row) 

    # Go through the minefield and fill the grid
    for r in range(rows):
        for c in range(cols):
            if minefield[r][c] == "#":
                grid[r][c] = "#"  # If there's a mine, place a mine in the result grid
            else:
                mine_count = 0
                # Check all adjacent cells
                for dr, dc in compass:
                    nr, nc = r + dr, c + dc
                    if bounds(nr, nc) and minefield[nr][nc] == '#':
                        mine_count += 1
                grid[r][c] = str(mine_count)  # Store the number of adjacent mines
    
    return grid

#Given
input = [
    ["-", "-", "-", "#", "#"],
    ["-", "#", "-", "-", "-"],
    ["-", "-", "#", "-", "-"],
    ["-", "#", "#", "-", "-"],
    ["-", "-", "-", "-", "-"]
]

#Get the output grid with mine counts
output = minesweeper(input)

# Print the result
for row in output:
    print(" ".join(row))