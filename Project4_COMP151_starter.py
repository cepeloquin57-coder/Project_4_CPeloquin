# Starter Code
import random
import matplotlib.pyplot as plt
from pathlib import Path
file_path = Path("space_discoveries.txt")
class SpaceExplorer:
    def __init__(self, explorer_name):
        self.explorer_name = explorer_name
        self.discoveries = []
        self.colors = ['red','orange','yellow','green','blue','violet']
        self.planets = ['Mercury','Venus','Earth','Mars','Jupiter','Saturn','Uranus','Neptune']
        self.objects = ['Polaris','Betelgeuse','Altair','Sirius','Io','Titan','Enceladus','Ganymede','Ceres','Eris','Chiron']
    def save_discoveries(self):
        with file_path.open('w') as file:
            file.write(self.explorer_name)
            for i in range(len(self.discoveries)):
                file.write(f"\n{self.discoveries[i]}")
    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects!")
            return

        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("#191970")
        plt.gcf().set_facecolor("#191970")

        # Draw background stars first
        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="white", s=12)

        # Draw the discovered space objects
        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)

            color = random.choice(self.colors)

            # Use much larger circles
            size = random.randint(1800, 3500)

            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )

            # Larger labels underneath each object
            plt.text(
                x, y - 12,
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )

        plt.title(
            self.explorer_name + "'s Space Discoveries",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()
    def explore_space(self):
        a = random.randint(1, 2)
        if a == 1:
            planet = random.choice(self.planets)
            if planet not in self.discoveries:
                print(f"You have discovered {planet}!")
                self.discoveries.append(planet)
            else:
                print(f"You went back to {planet}!")
        elif a == 2:
            obj = random.choice(self.objects)
            if obj not in self.discoveries:
                print(f"You have discovered {obj}!")
                self.discoveries.append(obj)
            else:
                print(f"You went back to {obj}!")


try:
    content = file_path.read_text().splitlines()
    print(f"There is a pre-existing save for an explorer named {content[0]}.")
    saved = input(f"Do you want to use {content[0]}'s save? (y/n): ")
    if saved == "y":
        explorer = SpaceExplorer(content[0])
        explorer.discoveries = content[1:]
    else:
        "Okay! Starting new game"
        explorer = SpaceExplorer(input("Enter explorer name: "))
except FileNotFoundError:
    explorer = SpaceExplorer(input("Enter explorer name: "))
running = True
while running == True:
    print (f"Hello, {explorer.explorer_name}! What would you like to do?\n"
           f"1. Explore Space\n"
           f"2. View Discoveries\n"
           f"3. Display Space Scene\n"
           f"4. Save and Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        going = True
        while going == True:
                explorer.explore_space()
                decision = input("Do you want to explore again? (y/n): ")
                if decision == "y":
                    going = True
                elif decision == "n":
                    going = False
                else:
                    print("Oops! Invalid choice! Returning to menu")
                    going = False
    elif choice == "2":
        if len(explorer.discoveries) == 0:
            print("Explore space first to discover objects!")
        else:
            for discovery in explorer.discoveries:
                print(f"Discovered: {discovery}")
    elif choice == "3":
        explorer.display_space()
    elif choice == "4":
        explorer.save_discoveries()
        running = False
    else:
        print("Please enter a valid choice!")