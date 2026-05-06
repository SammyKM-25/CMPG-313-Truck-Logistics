import heapq
import time

# 1. Complete Graph - All cities with their connections
graph = {
    "Disaneng": ["Mahikeng", "Madibogo", "Mnabatho"],
    "Mahikeng": ["Disaneng", "Mmabatho", "Slurry", "Bakerville", "Madibogo", "Zeerust"],
    "Mmabatho": ["Mahikeng", "Slurry"],
    "Mnabatho": ["Disaneng", "Slurry"],
    "Slurry": ["Mahikeng", "Mmabatho", "Mnabatho", "Zeerust", "Groot Marico", "Bakerville", "Lichtenburg"],
    "Zeerust": ["Mahikeng", "Slurry", "Groot Marico"],
    "Groot Marico": ["Slurry", "Zeerust", "Bakerville"],
    "Bakerville": ["Mahikeng", "Slurry", "Groot Marico", "Lichtenburg", "Sannieshof"],
    "Lichtenburg": ["Slurry", "Bakerville", "Coligny", "Ottosdal"],
    "Coligny": ["Lichtenburg", "Ottosdal"],
    "Ottosdal": ["Coligny", "Lichtenburg", "Sannieshof", "Delareyville"],
    "Sannieshof": ["Bakerville", "Ottosdal", "Delareyville", "Madibogo"],
    "Delareyville": ["Ottosdal", "Sannieshof", "Madibogo"],
    "Madibogo": ["Disaneng", "Mahikeng", "Sannieshof", "Delareyville"]
}

# 2. Distances between cities (km)
weights = {
    ("Disaneng", "Mahikeng"): 45,
    ("Disaneng", "Madibogo"): 60,
    ("Disaneng", "Mnabatho"): 38,
    ("Mahikeng", "Mmabatho"): 10,
    ("Mahikeng", "Slurry"): 20,
    ("Mahikeng", "Bakerville"): 35,
    ("Mahikeng", "Madibogo"): 30,
    ("Mahikeng", "Zeerust"): 55,
    ("Mmabatho", "Slurry"): 15,
    ("Mnabatho", "Slurry"): 30,
    ("Slurry", "Zeerust"): 35,
    ("Slurry", "Groot Marico"): 40,
    ("Slurry", "Bakerville"): 25,
    ("Slurry", "Lichtenburg"): 28,
    ("Zeerust", "Groot Marico"): 40,
    ("Groot Marico", "Bakerville"): 35,
    ("Bakerville", "Lichtenburg"): 25,
    ("Bakerville", "Sannieshof"): 42,
    ("Lichtenburg", "Coligny"): 20,
    ("Lichtenburg", "Ottosdal"): 45,
    ("Coligny", "Ottosdal"): 35,
    ("Ottosdal", "Sannieshof"): 25,
    ("Ottosdal", "Delareyville"): 30,
    ("Sannieshof", "Delareyville"): 28,
    ("Sannieshof", "Madibogo"): 35,
    ("Delareyville", "Madibogo"): 35
}

# 3. Heuristic values (traffic cost to Coligny - Goal)
heuristic = {
    "Disaneng": 70,
    "Mahikeng": 50,
    "Mmabatho": 55,
    "Mnabatho": 55,
    "Slurry": 45,
    "Zeerust": 65,
    "Groot Marico": 75,
    "Bakerville": 30,
    "Lichtenburg": 20,
    "Coligny": 0,
    "Ottosdal": 25,
    "Sannieshof": 40,
    "Delareyville": 55,
    "Madibogo": 60
}

def get_cost(a, b, weights):
    if (a, b) in weights:
        return weights[(a, b)]
    elif (b, a) in weights:
        return weights[(b, a)]
    else:
        raise ValueError(f"No weight found between '{a}' and '{b}'")

def astar(graph, weights, heuristic, start, goal):
    open_set = []
    heapq.heappush(open_set, (heuristic[start], start))
    
    came_from = {}
    
    g_score = {node: float("inf") for node in graph}
    g_score[start] = 0
    
    f_score = {node: float("inf") for node in graph}
    f_score[start] = heuristic[start]
    
    visited_order = []
    
    while open_set:
        _, current = heapq.heappop(open_set)
        
        if current not in visited_order:
            visited_order.append(current)
        
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path, visited_order, g_score[goal]
        
        for neighbor in graph[current]:
            travel_cost = get_cost(current, neighbor, weights)
            tentative_g = g_score[current] + travel_cost
            
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic[neighbor]
                heapq.heappush(open_set, (f_score[neighbor], neighbor))
    
    return None, visited_order, float("inf")

def simulate_path(path, visited_order, total_cost):
    print("\n" + "=" * 60)
    print("TRUCK SIMULATION STARTED")
    print("=" * 60)
    print("\nTruck is traveling...\n")
    
    for node in path:
        print(f"[TRUCK] Now at: {node}")
        time.sleep(1)
    
    print("\n" + "=" * 60)
    print("DESTINATION REACHED!")
    print("=" * 60)
    
    print("\nJOURNEY SUMMARY:")
    print("-" * 40)
    print(f"Visited Order (explored): {visited_order}")
    print(f"Optimal Path (taken): {' -> '.join(path)}")
    print(f"Total Cost: {total_cost} km")
    print("=" * 60)

def main():
    start = "Disaneng"
    goal = "Coligny"
    
    print("=" * 60)
    print("A* SEARCH - TRUCK LOGISTICS ROUTE OPTIMIZATION")
    print("=" * 60)
    print(f"\nStart: {start}")
    print(f"Goal: {goal}")
    print(f"Heuristic h({goal}): {heuristic[goal]}")
    print("\n" + "-" * 60)
    
    path, visited_order, total_cost = astar(graph, weights, heuristic, start, goal)
    
    if path:
        print(f"\n[SUCCESS] OPTIMAL ROUTE FOUND!")
        print(f"  Route: {' -> '.join(path)}")
        print(f"  Total Distance: {total_cost} km")
        print(f"  Cities visited: {len(path)}")
        
        print("\n" + "-" * 60)
        print("STEP-BY-STEP A* CALCULATION:")
        print("-" * 60)
        
        cumulative_g = 0
        for i in range(len(path) - 1):
            current = path[i]
            next_city = path[i+1]
            travel = get_cost(current, next_city, weights)
            cumulative_g += travel
            f = cumulative_g + heuristic[next_city]
            
            print(f"\nStep {i+1}: {current} -> {next_city}")
            print(f"  Travel cost (g)     : {travel} km")
            print(f"  Cumulative g        : {cumulative_g} km")
            print(f"  Heuristic h({next_city}): {heuristic[next_city]}")
            print(f"  f-cost = g + h      : {cumulative_g} + {heuristic[next_city]} = {f}")
        
        simulate_path(path, visited_order, total_cost)
        
    else:
        print(f"\n[ERROR] No path found from {start} to {goal}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()