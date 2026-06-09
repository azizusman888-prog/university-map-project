university_map = {
    "Main Gate": {
        "Faculty of Mechanical Engineering": 7,  
        "Gicafe": 6                               
    },

    "Gicafe": {
        "Main Gate": 6,
        "Faculty of CS and EE": 3
    },

    "Faculty of CS and EE": {
        "Gicafe": 3,
        "Faculty of Basic Sciences": 1
    },

    "Faculty of Basic Sciences": {
        "Faculty of CS and EE": 1,
        "Hostel 11": 8,
        "Hostel 12": 8,
        "Mess Halls": 2
    },

    "Faculty of Mechanical Engineering": {
        "Main Gate": 7,
        "Faculty of Chemical & Materials Engineering": 3
    },

    "Faculty of Chemical & Materials Engineering": {
        "Faculty of Mechanical Engineering": 3,
        "TUC": 10
    },

    "TUC": {
        "Faculty of Chemical & Materials Engineering": 10
    },

    "Hostel 11": {
        "Faculty of Basic Sciences": 8,
        "Hostel 12": 1,
        "Mess Halls": 3
    },

    "Hostel 12": {
        "Faculty of Basic Sciences": 8,
        "Hostel 11": 1
    },

    "Mess Halls": {
        "Faculty of Basic Sciences": 2,
        "Hostel 11": 3
    }  
}

print("========== GIKI NAVIGATOR ==========")
print("Select locations by number")

locations = list(university_map)

for i, loc in enumerate(locations, start=1):
    print(f"{i:>2}. {loc}")

print()



def get_location_number(prompt):
    while True:
        user_input = input(prompt)

        if user_input == "":
            print("❌ Please enter a valid number")
            continue

        is_number = True
        for ch in user_input:
            if ch < '0' or ch > '9':
                is_number = False
                break

        if not is_number:
            print("❌ Please enter a valid number")
            continue

        number = int(user_input)

        if number < 1 or number > len(locations):
            print("❌ Number out of range, choose again.")
        else:
            return locations[number - 1]

start_location = get_location_number("Enter START location number: ")
end_location = get_location_number("Enter DESTINATION number: ")

 
def closest_node(distances, visited):
    min_distance = float('inf')
    min_node = None

    for node in distances:
        if node not in visited and distances[node] < min_distance:
            min_distance = distances[node]
            min_node = node

    return min_node

# ========= DIJKSTRA =========
def dijkstra(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    previous = {node: None for node in graph}
    visited = set()

    while len(visited) < len(graph):
        current = closest_node(distances, visited)
        if current is None:
            break

        visited.add(current)

        for neighbor, time in graph[current].items():
            if neighbor not in visited:
                new_dist = distances[current] + time
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current

    # Build path
    path = []
    node = end
    while node is not None:
        path.insert(0, node)
        node = previous[node]

    if path[0] != start:
        return None, float('inf')

    return path, distances[end]

# ========= OUTPUT =========
print("\n🔍 Calculating shortest route...")
path, total_time = dijkstra(university_map, start_location, end_location)

if path:
    print("✅ Shortest Path Found:")
    print(" → ".join(path))
    print(f"⏱️ Total Travel Time: {total_time} minutes")
else:
    print("❌ No path found.")


    
    