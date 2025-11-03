import requests
import folium
import itertools
import numpy as np

# OSRM public API endpoints
OSRM_TABLE_API_URL = "http://router.project-osrm.org/table/v1/driving/"
OSRM_DIRECTIONS_API_URL = "http://router.project-osrm.org/route/v1/driving/"

# Define 10 locations within Chennai (latitude, longitude)
locations = [
    (13.082680, 80.270718),  # Chennai Central
    (13.060422, 80.249583),  # Marina Beach
    (13.047487, 80.219476),  # Kapaleeshwarar Temple
    (13.036826, 80.268761),  # Guindy National Park
    (13.086435, 80.194529),  # IIT Madras
    (13.091503, 80.284647),  # Valluvar Kottam
    (13.114681, 80.286736),  # Express Avenue Mall
    (13.048440, 80.211060),  # Santhome Cathedral
    (13.052157, 80.220962),  # Besant Nagar Beach
    (13.062047, 80.242036),  # Government Museum Chennai
]

location_names = [
    "Chennai Central",
    "Marina Beach",
    "Kapaleeshwarar Temple",
    "Guindy National Park",
    "IIT Madras",
    "Valluvar Kottam",
    "Express Avenue Mall",
    "Santhome Cathedral",
    "Besant Nagar Beach",
    "Government Museum Chennai",
]

# Function to calculate the distance matrix using OSRM Table API
def get_distance_matrix(locations):
    coordinates = ";".join([f"{lon},{lat}" for lat, lon in locations])
    response = requests.get(f"{OSRM_TABLE_API_URL}{coordinates}?annotations=distance")
    data = response.json()
    return data['distances']

# Brute-force TSP solver
def solve_tsp_brute_force(distance_matrix, start_node=0):
    n = len(distance_matrix)
    nodes = list(range(n))
    nodes.remove(start_node)  # Exclude start node for permutations
    
    min_distance = float('inf')
    best_route = None

    # Generate all permutations of nodes excluding the start node
    for perm in itertools.permutations(nodes):
        current_distance = 0
        current_route = [start_node] + list(perm) + [start_node]  # Return to start node

        # Calculate total distance for this route
        for i in range(len(current_route) - 1):
            current_distance += distance_matrix[current_route[i]][current_route[i + 1]]

        # Update the best route if a shorter distance is found
        if current_distance < min_distance:
            min_distance = current_distance
            best_route = current_route

    return best_route, min_distance

# Get the distance matrix and solve TSP using brute-force
distance_matrix = get_distance_matrix(locations)
route, min_distance = solve_tsp_brute_force(distance_matrix, start_node=0)

# Get the optimized route coordinates and names
optimized_route = [locations[i] for i in route]
optimized_names = [location_names[i] for i in route]

# Request road-following routes for each segment
road_geometry = []
for i in range(len(optimized_route) - 1):
    start = optimized_route[i]
    end = optimized_route[i + 1]
    segment_coordinates = f"{start[1]},{start[0]};{end[1]},{end[0]}"

    response = requests.get(f"{OSRM_DIRECTIONS_API_URL}{segment_coordinates}?geometries=geojson")
    data = response.json()

    # Append geometry for the segment
    if 'routes' in data:
        segment_geometry = data['routes'][0]['geometry']['coordinates']
        road_geometry.extend(segment_geometry)
    else:
        print(f"Error fetching segment between {start} and {end}")

# Convert road geometry to (lat, lon) for folium
road_geometry_latlon = [(lat, lon) for lon, lat in road_geometry]

# Create a folium map
map = folium.Map(location=optimized_route[0], zoom_start=13)  # Start zoomed at the starting point

# Add markers for each location with custom colors
for i, (lat, lon) in enumerate(optimized_route):
    route_number = str(i) if i > 0 else "0"  # Label start and end as 0
    color = "#34A853" if route_number == "0" else "#4285F4"  # Green for start/end, Blue for others

    folium.Marker(
        location=(lat, lon),
        icon=folium.DivIcon(
            html=f"""
            <div style="
                background-color: {color};
                color: white;
                border-radius: 50%;
                text-align: center;
                font-size: 12px;
                width: 30px;
                height: 30px;
                line-height: 30px;">
                {route_number}
            </div>
            """
        ),
        popup=f"<b>Route {route_number}:</b> {optimized_names[i]}",
    ).add_to(map)

# Draw the road-following route
folium.PolyLine(road_geometry_latlon, color="blue", weight=2.5, opacity=1).add_to(map)

# Save the map and print the shortest distance
map.save("optimized_route_brute_force.html")
print(f"Map saved as optimized_route_brute_force.html")
print(f"Shortest Distance: {min_distance / 1000:.2f} km")  # Convert meters to kilometers
