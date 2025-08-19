import numpy as np

def connected_edges(city, map):
    forward_edges = map[map['Start'] == city]
    backward_edges = map[map['Destination'] == city]
    
    # Behöver få ut en lista med gamla indexes.
    new_city_map = pd.concat([forward_edges, backward_edges]).reset_index(drop=True)

    return new_city_map # <- index

def find_shortest_path(start, destination):
    if destination.empty:
        return None, None, None

    cost_indx = destination['Distances'].idxmin()
    low_cost = destination['Distances'].iloc[cost_indx]
    new_start = destination['Start'].iloc[cost_indx]
    new_dest = destination['Destination'].iloc[cost_indx]

    print(f"Start point: {start}. New_start: {new_start}. New_dest: {new_dest}. Low_cost: {low_cost}")
    if start == new_dest:
        print(f"Returning: {new_start}")
        return new_start, low_cost, cost_indx

    print(f"Returning: {new_dest}")
    return new_dest, low_cost, cost_indx

def find_edges(city_list):
    if len(city_list) == 0:
        return True
    return False

def Big_F_org(start, map, current_path = [], value = 0, best_value = np.inf, f_found = False, visited = None):
   
    if visited is None:
        visited = []

    visited.append(start)
    new_visited = visited.copy()

    current_path = current_path.copy()
    current_path.append((start, value))

    if start == 'F':
        f_found = True
        print(f'Big F Found! Current path looks like: {current_path}')
        return current_path, value, f_found
    
    city_list = connected_edges(start, map)
    
    # A > B > [edges]
    if find_edges(city_list):
        return current_path, value, f_found
    count = 0
    
    for _ in range(len(city_list)):
        print(f"{start} can visit {len(city_list)} cities.")
        count += 1        
        dest, smallest_value, indx = find_shortest_path(start, city_list)
        city_list = city_list.drop(city_list.index[indx]).reset_index(drop=True)

        if dest in visited:
            print(f"Already visited {dest}")    
            continue

        print(f"From: {start}. To: {dest}. Cost: {smallest_value}. Cost to get to {start}: {value}. Total value: {smallest_value + value}")
        debug_path = current_path.copy()
        debug_path.append((dest, value+smallest_value))
        print(f"Best path looks like: {current_path}, with next destination: {debug_path}")

        if (value + smallest_value) > best_value:
            print(f"Path is worse than previously found better path. Current path: {debug_path}, value: {value+smallest_value}. Best value: {best_value}")
            continue

        path, path_value, new_f_found = Big_F_org(dest, map, current_path, value + smallest_value, best_value, f_found = False, visited = new_visited, Origin = False)
        print(f"Returned to {start} from {dest}!")
        print("path_value", path_value, "best_value", best_value)
        if path_value < best_value and new_f_found:
            f_found = True
            print("Found a better path!")
            best_value = path_value
            best_path = path.copy()
            print("Best_path:", best_path, "value:", best_value)
        elif path_value > best_value:
            print(f"Path is worse than previously found better path. Current path: {path}, value: {path_value}. Best value: {best_value}")
            if f_found:
                return best_path, best_value, f_found
            return current_path, best_value, f_found
        
    if f_found: 
        return best_path, best_value, f_found
    else:
        return current_path, value, False
    