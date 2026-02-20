import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime
import random


class TaskTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("� Task Tracker - 20 Day Challenge")
        self.root.geometry("950x750")
        self.root.resizable(False, False)
        self.root.configure(bg="#FFF5E6")  # Warm cream background
        
        # Data file
        self.data_file = "task_progress.json"
        self.load_data()
        
        # Reward tiers
        self.reward_tiers = {
            range(1, 2): 10,
            range(2, 4): 20,
            range(4, 8): 25,
            range(8, 15): 30,
            range(15, 20): 40,
            range(20, 21): 50
        }
        
        self.bonus_days = [5, 10, 15, 20]
        self.bonus_amount = (50, 300)
        
        self.setup_ui()
        self.update_display()
    
    def load_data(self):
        """Load progress from file or initialize new data"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                self.data = json.load(f)
                # Ensure new fields exist for backwards compatibility
                if "current_streak" not in self.data:
                    self.data["current_streak"] = 0
                if "streak_bonuses_awarded" not in self.data:
                    self.data["streak_bonuses_awarded"] = [False, False, False, False]
                if "streak_bonus_amounts" not in self.data:
                    self.data["streak_bonus_amounts"] = [0, 0, 0, 0]
                # Convert old True/False to new 0/1/-1 system
                if self.data["completed_days"] and isinstance(self.data["completed_days"][0], bool):
                    self.data["completed_days"] = [1 if x else 0 for x in self.data["completed_days"]]
        else:
            self.data = {
                "completed_days": [0] * 20,  # 0=not marked, 1=completed, -1=missed
                "current_streak": 0,  # Track the active consecutive day streak
                "total_earned": 0,
                "bonuses_earned": 0,
                "bonus_count": 0,
                "streak_bonuses_awarded": [False, False, False, False],
                "streak_bonus_amounts": [0, 0, 0, 0]
            }
            self.save_data()
    
    def save_data(self):
        """Save progress to file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f)
    
    def setup_ui(self):
        """Create the cute animal-themed UI"""
        # Header with natural earthy tones
        header_frame = tk.Frame(self.root, bg="#8B7355", height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)

        title_label = tk.Label(
            header_frame,
            text="🐸 可可'S 20-DAY CHALLENGE 🐸",
            font=("Arial", 22, "bold"),
            fg="#FFFFFF",
            bg="#8B7355"
        )
        title_label.pack(pady=15)

        subtitle_label = tk.Label(
            header_frame,
            text="Hop into Success! Complete Your Daily Tasks 🎉",
            font=("Arial", 10),
            fg="#FFFFFF",
            bg="#8B7355"
        )
        subtitle_label.pack()
        
        # Stats Frame with natural tones
        stats_frame = tk.Frame(self.root, bg="#F5EDE3", relief=tk.RAISED, bd=3)
        stats_frame.pack(fill=tk.X, padx=15, pady=12)

        # Left stats - Earned Money
        left_stats = tk.Frame(stats_frame, bg="#E8DCC8")
        left_stats.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10, ipady=8)
        left_stats.configure(relief=tk.RIDGE, bd=2)

        tk.Label(
            left_stats,
            text="💰 Total Earned",
            font=("Arial", 11, "bold"),
            fg="#7A5B3E",
            bg="#E8DCC8"
        ).pack(anchor=tk.CENTER)

        self.total_label = tk.Label(
            left_stats,
            text="$0",
            font=("Arial", 24, "bold"),
            fg="#8B6F47",
            bg="#E8DCC8"
        )
        self.total_label.pack(anchor=tk.CENTER, pady=(5, 0))
        
        # Middle stats - Streak
        middle_stats = tk.Frame(stats_frame, bg="#D9E8D9")
        middle_stats.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10, ipady=8)
        middle_stats.configure(relief=tk.RIDGE, bd=2)

        tk.Label(
            middle_stats,
            text="🔥 Streak Counter",
            font=("Arial", 11, "bold"),
            fg="#5B7A5B",
            bg="#D9E8D9"
        ).pack(anchor=tk.CENTER)

        self.streak_label = tk.Label(
            middle_stats,
            text="0",
            font=("Arial", 24, "bold"),
            fg="#6B8E6B",
            bg="#D9E8D9"
        )
        self.streak_label.pack(anchor=tk.CENTER, pady=(5, 0))
        
        # Right stats - Potential
        right_stats = tk.Frame(stats_frame, bg="#E6DFE5")
        right_stats.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10, ipady=8)
        right_stats.configure(relief=tk.RIDGE, bd=2)

        tk.Label(
            right_stats,
            text="⭐ Potential Max",
            font=("Arial", 11, "bold"),
            fg="#6B5B7A",
            bg="#E6DFE5"
        ).pack(anchor=tk.CENTER)

        self.potential_label = tk.Label(
            right_stats,
            text="$0",
            font=("Arial", 24, "bold"),
            fg="#8B7A9E",
            bg="#E6DFE5"
        )
        self.potential_label.pack(anchor=tk.CENTER, pady=(5, 0))
        
        # Days grid
        grid_frame = tk.Frame(self.root, bg="#FFF5E6")
        grid_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        tk.Label(
            grid_frame,
            text="🎯 Your 20-Day Journey 🎯",
            font=("Arial", 14, "bold"),
            fg="#8B7355",
            bg="#FFF5E6"
        ).pack(anchor=tk.W, pady=(0, 12))
        
        self.day_buttons = []
        buttons_frame = tk.Frame(grid_frame, bg="#FFF5E6")
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create day buttons in a 5x4 grid
        for i in range(20):
            if i % 5 == 0:
                row_frame = tk.Frame(buttons_frame, bg="#FFF5E6")
                row_frame.pack(fill=tk.X, pady=6)
            
            btn = tk.Button(
                row_frame,
                text=f"Day {i+1}\n$0",
                width=14,
                height=2,
                font=("Arial", 9, "bold"),
                command=lambda day=i: self.toggle_day(day),
                bg="#D9D9D9",
                fg="#2F2F2F",
                activebackground="#BFBFBF",
                relief=tk.RAISED,
                bd=3
            )
            btn.pack(side=tk.LEFT, padx=4, fill=tk.BOTH, expand=True)
            self.day_buttons.append(btn)
        
        # Footer with buttons
        footer_frame = tk.Frame(self.root, bg="#FFF5E6")
        footer_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Button(
            footer_frame,
            text="🔄 Start Over",
            font=("Arial", 10, "bold"),
            command=self.reset_all,
            bg="#FF6B6B",
            fg="white",
            padx=15,
            pady=8,
            relief=tk.RAISED,
            bd=3,
            activebackground="#FF5555"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            footer_frame,
            text="📊 View Stats",
            font=("Arial", 10, "bold"),
            command=self.export_stats,
            bg="#6BBF59",
            fg="white",
            padx=15,
            pady=8,
            relief=tk.RAISED,
            bd=3,
            activebackground="#5AA847"
        ).pack(side=tk.LEFT, padx=5)
    
    def get_day_reward(self, day_num):
        """Get reward for a specific day (1-indexed)"""
        for tier_range, amount in self.reward_tiers.items():
            if day_num in tier_range:
                return amount
        return 0
    
    def calculate_current_streak(self):
        """Calculate streak: consecutive 1s from either start or after the last -1"""
        # Find the last -1 (missed day) position
        last_missed = -1
        for i in range(19, -1, -1):
            if self.data["completed_days"][i] == -1:
                last_missed = i
                break
        
        # Count consecutive 1s starting from the position after last_missed (or from start if no -1)
        start_pos = last_missed + 1
        streak = 0
        for i in range(start_pos, 20):
            if self.data["completed_days"][i] == 1:
                streak += 1
            else:
                # Stop at first non-completed day (0 or -1)
                break
        
        return streak
    
    def calculate_earned_reward(self):
        """Calculate reward based on current streak reaching multiples of 5"""
        streak = self.data["current_streak"]
        bonus_reward = 0
        
        # Check if streak is a multiple of 5 and we haven't awarded this milestone yet
        milestone_index = -1
        if streak == 5:
            milestone_index = 0
        elif streak == 10:
            milestone_index = 1
        elif streak == 15:
            milestone_index = 2
        elif streak == 20:
            milestone_index = 3
        
        # Award bonus if this is a new milestone and it hasn't been awarded in this streak
        if milestone_index >= 0 and not self.data["streak_bonuses_awarded"][milestone_index]:
            bonus_reward = random.randint(self.bonus_amount[0], self.bonus_amount[1])
            self.data["streak_bonuses_awarded"][milestone_index] = True
            self.data["streak_bonus_amounts"][milestone_index] = bonus_reward
            self.data["bonuses_earned"] += bonus_reward
            self.data["bonus_count"] += 1
        
        return bonus_reward
    
    def toggle_day(self, day_idx):
        """Mark day as completed or missed with confirmation"""
        day_num = day_idx + 1
        
        # Check if day is already marked (1 or -1)
        if self.data["completed_days"][day_idx] != 0:
            messagebox.showwarning(
                "⚠️ Already Marked",
                f"Day {day_num} has already been marked.\n"
                f"Cannot update once set."
            )
            return
        
        # Check if all previous days are marked
        for i in range(day_idx):
            if self.data["completed_days"][i] == 0:
                messagebox.showwarning(
                    "⚠️ Cannot Skip Days",
                    f"Day {i + 1} is not yet marked.\n"
                    f"Please mark all previous days before Day {day_num}."
                )
                return
        
        # Show confirmation dialog
        response = messagebox.askyesnocancel(
            f"Day {day_num} Status",
            f"Did you complete the task on Day {day_num}?\n\n"
            f"Yes = Completed ✓\n"
            f"No = Missed ✗\n"
            f"Cancel = Don't mark",
            icon=messagebox.QUESTION
        )
        
        if response is None:
            # User clicked Cancel
            return
        
        old_streak = self.data["current_streak"]
        
        if response:
            # Mark as COMPLETED (1)
            self.data["completed_days"][day_idx] = 1
        else:
            # Mark as MISSED (-1)
            self.data["completed_days"][day_idx] = -1
            # Reset bonuses immediately when a day is missed
            self.data["streak_bonuses_awarded"] = [False, False, False, False]
            self.data["streak_bonus_amounts"] = [0, 0, 0, 0]
        
        # Recalculate streak using the new logic (from start or after last missed day)
        new_streak = self.calculate_current_streak()
        self.data["current_streak"] = new_streak
        
        # Check for bonus if this is a completed day and streak hits a milestone
        bonus_reward = 0
        if response and new_streak > old_streak:
            # Only check for bonus if this was a completion
            bonus_reward = self.calculate_earned_reward()
        
        self.recalculate_totals()
        
        if not response:
            messagebox.showinfo(
                "⚠️ Streak Broken",
                f"Day {day_num} marked as missed.\n"
                f"Your consecutive streak has been reset to 0."
            )
        elif bonus_reward > 0:
            messagebox.showinfo(
                "🎉 Bonus!",
                f"Streak of {self.data['current_streak']} Days!\n"
                f"Bonus Reward: ${bonus_reward}"
            )
        
        self.save_data()
        self.update_display()
    
    def recalculate_totals(self):
        """Recalculate all totals from scratch"""
        self.data["total_earned"] = 0
        
        # Calculate daily rewards for ALL completed days (1s only)
        for i in range(20):
            if self.data["completed_days"][i] == 1:  # Only count completed (1), not missed (-1)
                daily_reward = self.get_day_reward(i + 1)
                self.data["total_earned"] += daily_reward
        
        # Add back bonuses that were earned in the current streak
        for i in range(4):
            if self.data["streak_bonus_amounts"][i] > 0:
                self.data["total_earned"] += self.data["streak_bonus_amounts"][i]
    
    def update_display(self):
        """Update all display elements"""
        # Update day buttons
        for i, status in enumerate(self.data["completed_days"]):
            btn = self.day_buttons[i]
            day_num = i + 1
            reward = self.get_day_reward(day_num)
            
            if status == 1:
                # Completed - Green with checkmark
                btn.configure(
                    bg="#52B788",
                    fg="#FFFFFF",
                    text=f"Day {day_num}\n🎉 ${reward}",
                    state=tk.DISABLED,
                    activebackground="#40916C"
                )
            elif status == -1:
                # Missed - Red with X
                btn.configure(
                    bg="#D62828",
                    fg="#FFFFFF",
                    text=f"Day {day_num}\n💔",
                    state=tk.DISABLED,
                    activebackground="#BB1C1C"
                )
            else:
                # Not marked yet - Neutral grey
                btn.configure(
                    bg="#D9D9D9",
                    fg="#2F2F2F",
                    text=f"Day {day_num}\n${reward}",
                    state=tk.NORMAL,
                    activebackground="#BFBFBF"
                )
        
        # Update stats
        self.total_label.config(text=f"${self.data['total_earned']}")
        
        streak = self.data["current_streak"]
        self.streak_label.config(text=str(streak))
        
        # Calculate potential max - remaining daily rewards + remaining bonuses at max value
        remaining_earned = 0
        
        # Add remaining days' rewards from current streak position
        for i in range(self.data["current_streak"], 20):
            remaining_earned += self.get_day_reward(i + 1)
        
        # Calculate remaining streak bonuses
        remaining_bonuses = 0
        streak_milestones = [5, 10, 15, 20]
        for idx, milestone in enumerate(streak_milestones):
            if not self.data["streak_bonuses_awarded"][idx]:
                remaining_bonuses += self.bonus_amount[1]  # Max bonus ($200)
        
        potential_max = remaining_earned + remaining_bonuses
        self.potential_label.config(text=f"${potential_max}")
    
    def reset_all(self):
        """Reset all progress"""
        if messagebox.askyesno("Reset", "Are you sure you want to reset all progress?"):
            self.data = {
                "completed_days": [0] * 20,  # 0=not marked, 1=completed, -1=missed
                "current_streak": 0,
                "total_earned": 0,
                "bonuses_earned": 0,
                "bonus_count": 0,
                "streak_bonuses_awarded": [False, False, False, False],
                "streak_bonus_amounts": [0, 0, 0, 0]
            }
            self.save_data()
            self.update_display()
    
    def export_stats(self):
        """Export statistics"""
        completed_count = sum(1 for x in self.data["completed_days"] if x == 1)  # Only count completed (1)
        missed_count = sum(1 for x in self.data["completed_days"] if x == -1)  # Count missed (-1)
        streak = self.data["current_streak"]
        
        stats = f"""
Task Tracker Statistics
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Earned: ${self.data['total_earned']}
Days Completed: {completed_count}/20
Days Missed: {missed_count}/20
Consecutive Days Streak: {streak}
Bonuses Earned: {self.data['bonus_count']} x ${self.data['bonuses_earned']//max(1, self.data['bonus_count'])} avg
Total from Bonuses: ${self.data['bonuses_earned']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        
        messagebox.showinfo("Statistics", stats)


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskTracker(root)
    root.mainloop()
