import random
import time

class ZenVacAgent:
    """
    An autonomous agent designed to navigate and sanitize a 3x3 environment
    using stochastic decision-making logic.
    """
    def __init__(self):
        # Environment Grid: '#' represents Dirt, '.' represents Clean
        self.grid = [[random.choice(['#', '.']) for _ in range(3)] for _ in range(3)]
        self.agent_x = random.randint(0, 2)
        self.agent_y = random.randint(0, 2)
        self.steps_taken = 0

    def display_environment(self):
        """Visualizes the current state of the grid and the agent's position."""
        print("-" * 15)
        for r in range(3):
            row_str = ""
            for c in range(3):
                if r == self.agent_x and c == self.agent_y:
                    row_str += f" [R] " # R represents the Robot
                else:
                    row_str += f"  {self.grid[r][c]}  "
            print(row_str)
        print("-" * 15)

    def is_fully_sanitized(self):
        """Checks if there is any remaining dirt in the environment."""
        return not any('#' in row for row in self.grid)

    def run_sanitation_protocol(self):
        """Main execution loop for the autonomous cleaning process."""
        print(f"🚀 ZenVac Initialized at coordinates: ({self.agent_x}, {self.agent_y})")
        self.display_environment()

        while not self.is_fully_sanitized():
            # Action: Clean if the current tile is dirty
            if self.grid[self.agent_x][self.agent_y] == '#':
                print(f"📍 Dirt detected at ({self.agent_x}, {self.agent_y}). Initiating sanitation...")
                self.grid[self.agent_x][self.agent_y] = '.'
                self.display_environment()
                time.sleep(0.5)

            # Navigation: Calculate valid moves based on spatial constraints
            possible_moves = []
            if self.agent_x > 0: possible_moves.append((-1, 0)) # North
            if self.agent_x < 2: possible_moves.append((1, 0))  # South
            if self.agent_y > 0: possible_moves.append((0, -1)) # West
            if self.agent_y < 2: possible_moves.append((0, 1))  # East

            # Decision: Randomly select the next move (Stochastic Navigation)
            dx, dy = random.choice(possible_moves)
            self.agent_x += dx
            self.agent_y += dy
            self.steps_taken += 1

        print("✅ MISSION COMPLETE: Environment fully sanitized.")
        print(f"📊 Total energy cycles used: {self.steps_taken}")

if __name__ == "__main__":
    vaccum_agent = ZenVacAgent()
    vaccum_agent.run_sanitation_protocol()