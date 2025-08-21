def largest_rectangle(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    max_area = 0
    
    # Try all possible rectangles
    for r1 in range(rows):
        for c1 in range(cols):
            for r2 in range(r1, rows):
                for c2 in range(c1, cols):
                    # Check if all cells have same digit
                    digit = matrix[r1][c1]
                    same = True
                    
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            if matrix[i][j] != digit:
                                same = False
                                break
                        if not same:
                            break
                    
                    # Calculate area if valid
                    if same:
                        area = (r2 - r1 + 1) * (c2 - c1 + 1)
                        max_area = max(max_area, area)
    
    return max_area

# Example
matrix = [["1","0","1","0","0"],
          ["1","0","1","1","1"],
          ["1","1","1","1","1"],
          ["1","0","0","1","0"]]

area = largest_rectangle(matrix)
print("Max Rectangle Area:", area)