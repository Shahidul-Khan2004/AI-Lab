def is_valid(region, color, assignment, neighbors):
    if 'A' in assignment and 'A' == 'Red':
        return False
    if 'D' in assignment and 'D' != 'Blue':
        return False
    if 'B' in assignment and 'B' == 'Green':
        return False

    for neighbor in neighbors[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment, regions, colors, neighbors):
    if len(assignment) == len(regions):
        return assignment
    for region in regions:
        if region not in assignment:
            current_region = region
            break
    for color in colors:
        if is_valid(current_region, color, assignment, neighbors):
            assignment[current_region] = color
            result = backtrack(assignment, regions, colors, neighbors)
            if result is not None:
                return result
            del assignment[current_region]
    return None

regions = ['A', 'B', 'C', 'D']
colors = ['Red', 'Green', 'Blue']
neighbors = {'A': ['B', 'C'], 'B': ['A', 'C', 'D'],
             'C': ['A', 'B', 'D'], 'D': ['B', 'C']}

coloring = backtrack({}, regions, colors, neighbors)
print(coloring)
