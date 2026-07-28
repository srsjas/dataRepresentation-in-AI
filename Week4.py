# robot_location = "Room 3"
# print(robot_location)
#single fact / representation of one label / one vaue

# rooms = ["room1", "room2", "room3"]
# print(rooms)
# print(len(rooms))

# robot_statu = {
#     "location": "Room 3",
#     "batter": 90,
#     "carrying_item": False
# }

# print(robot_statu["location"])



# state = "off"

# def toggle(state):
#     return "on" if state == "off" else "off"

# state = toggle(state)
# print(state)


# connections = { #Rules
#     "Room 1": ["Room 2"],
#     "Room 2": ["Room 1", "Room 3"],
#     "Room 3" : ['Room 5', "Room 6"]
# }

# current_state = "Room 2" #state
# print("possible actions:", connections[current_state]) #action


# def can_dispense(balance, price): #rules
#     return balance >= price
# balance, price = 20, 15 #states
# if can_dispense(balance, price): #rules
#     balance -= price #action
#     print("Dispense. remaining:", balance)
# else:
#     print("Blocked: insufficient balance")



###############################################
#Activty 1

#ACTIVITY 1
maze = { "A": ["B"], "B": ["A", "C"], "C": ["B", "D"], "D": ["A", "C"]} 

start, goal = "C", "D"
seach_space = ["C", "A"]

frontier=maze[start]
search_space = list(maze.keys())

print(search_space)
print(frontier)
print(goal in frontier)
############################################

# current = start
# path = [current]

# while current != goal:
#     frontier = maze[current]
#     for neighbor in frontier:
#         if neighbor not in path:
#             current = neighbor
#             path.append(current)
#             break
# print(path)
# print(current == goal)


# maze = {
#     "A": ["B", "C"],
#     "B": ["A", "D", "E"],
#     "C": ["A", "F"],
#     "D": ["B"],
#     "E": ["B"],
#     "F": ["C", "G"],
#     "G": ["F"],
#     }


# def defs_find_path (maze, start, goal,path=None):
#     if path is None:
#         path = [start]
#     else:
#         path= path + [start]

#     print("Visiting", start, "| Path so far:", path)

#     if start == goal:
#         return path

#     for neighbor in maze[start]:
#         if neighbor not in path:
#             result = defs_find_path(maze, neighbor,goal, path)
#             if result:
#                 return result
            
#     return None
# print(defs_find_path (maze, "A", "G"))















# from collections import deque

# maze = {
#     "A": ["C", "D"], 
#     "B": ["A", "C", "B"],
#     "C": ["D", "E"],
#     "D": ["A", "B"],
#     "E": ["G"],
#     "F": ["D", "F"],
#     "G": ["A"],
#     }

# def bfs_find_path(maze, start, goal):
#     queue = deque([[start]])

#     visited = set()

#     while queue:
#         path = queue.popleft()
#         node = path[-1]

#         print("Exploring:", path)

#         if node == goal:
#             return path

#         if node not in visited:
#             visited.add(node)
#             for neighbor in maze[node]:
#                 queue.append(path +[neighbor])
#         return None

# print(bfs_find_path(maze, "A", "G")) 


