#Project1

def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()
def check_winner(board, player):
    win_combinations = [
        [0, 1, 2],  
        [3, 4, 5],  
        [6, 7, 8],  
        [0, 3, 6],  
        [1, 4, 7],
        [2, 5, 8],  
        [0, 4, 8],  
        [2, 4, 6]   
    ]
    for combo in win_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True

    return False
def check_tie(board):
    return " " not in board  
def get_player_input(player, board):
    while True:
        try:
            position = int(input(f"Player {player}, choose a position (1-9): "))

            if position < 1 or position > 9:
                print("Invalid input! Choose a number between 1 and 9.")
                continue

            if board[position - 1] != " ":
                print("That spot is already taken! Choose another one.")
                continue

            return position - 1  

        except ValueError:
            print("Invalid input! Please enter a valid number.")

def play_game():

    print("\n=== Welcome to Tic-Tac-Toe ===")
    board = [" "] * 9
    current_player = "X"  
    while True:
        print_board(board)
        move = get_player_input(current_player, board)
        board[move] = current_player
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins! 🎉")
            break
        if check_tie(board):
            print_board(board)
            print("It's a tie! 🤝")
            break
        current_player = "O" if current_player == "X" else "X"
    replay = input("Do you want to play again? (yes/no): ").lower()

    if replay == "yes":
        play_game()
    else:
        print("Thanks for playing! Goodbye!")

if __name__ == "__main__":
    play_game()




# Project 2: To-Do List Application
tasks = []

def add_task():
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print("Task added successfully!\n")

def view_tasks():
    if not tasks:
        print("No tasks in your To-Do list.\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks):
            print(f"{i}. {task}")
        print()

def delete_task():
    view_tasks()
    if tasks:
        try:
            index = int(input("Enter the index of the task to delete: "))
            if 0 <= index < len(tasks):
                deleted = tasks.pop(index)
                print(f"Deleted task: {deleted}\n")
            else:
                print("Invalid index! Try again.\n")
        except ValueError:
            print("Please enter a valid number!\n")


def main():
    while True:
        print("----- To-Do List Menu -----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Exiting the program... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

main()



#Project 3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import heapq

class Node:
    def __init__(self, position, g, h, parent=None):
        self.position = position
        self.g = g
        self.h = h
        self.f = g + h
        self.parent = parent

    def __lt__(self, other):
        return self.f < other.f

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, goal):
    rows, cols = grid.shape
    open_list = []
    heapq.heappush(open_list, Node(start, 0, heuristic(start, goal)))
    closed_set = set()

    while open_list:
        current = heapq.heappop(open_list)

        if current.position == goal:
            path = []
            while current:
                path.append(current.position)
                current = current.parent
            return path[::-1]

        closed_set.add(current.position)

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        for d in directions:
            new_pos = (current.position[0] + d[0], current.position[1] + d[1])

            if 0 <= new_pos[0] < rows and 0 <= new_pos[1] < cols:
                if grid[new_pos] == 1 or new_pos in closed_set:
                    continue

                g = current.g + 1
                h = heuristic(new_pos, goal)
                new_node = Node(new_pos, g, h, current)

                heapq.heappush(open_list, new_node)

    return None

def visualize(grid, path, start, goal):
    plt.imshow(grid, cmap="gray_r")

    if path:
        path_x = [x for x, y in path]
        path_y = [y for x, y in path]
        plt.scatter(path_y, path_x, s=50)  

    plt.scatter(start[1], start[0], c="green", s=100)
    plt.scatter(goal[1], goal[0], c="blue", s=100)

    plt.title("A* Pathfinding Visualization")
    plt.show()

def main():
    while True:
        print("\n--- Robot Path Planning using A* ---")

        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))

        grid = np.zeros((rows, cols), dtype=int)

        obs = int(input("Enter number of obstacles: "))
        for i in range(obs):
            r, c = map(int, input(f"Obstacle {i+1} position (row col): ").split())
            grid[r][c] = 1

        print("\nGrid before pathfinding:")
        print(pd.DataFrame(grid))

        start = tuple(map(int, input("Enter starting point (row col): ").split()))
        goal = tuple(map(int, input("Enter destination point (row col): ").split()))

        path = astar(grid, start, goal)

        if path:
            print("\nPath found:", path)
        else:
            print("\nNo valid path found!")

        print("\nGrid after pathfinding (shown in visualization)...")

        visualize(grid, path, start, goal)

        again = input("Do you want to try again? (y/n): ").lower()
        if again != "y":
            break

main()
