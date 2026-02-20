# 🐸 Froggy's 20-Day Challenge - Task Tracker

Welcome to the most adorable task tracking app! Complete your daily tasks for 20 consecutive days and earn rewards while building an amazing streak. With our cute frog mascot, Froggy, guiding you along the way, you'll stay motivated to hop into success! 🎉

## 🌟 Features

### ✨ Gamified Reward System
Earn money for completing daily tasks with increasing rewards as you progress:

| Days | Daily Reward |
|------|-------------|
| Day 1 | \$10\ |
| Days 2-3 | \$20\ |
| Days 4-7 | \$25\ |
| Days 8-14 | \$30\ |
| Days 15-19 | \$40\ |
| Day 20 | \$50\ |

💰 **Total Possible Earnings (without bonuses): \$570\**

### 🎊 Streak Bonus System
Maintain your streak and unlock bonus rewards:
- **5-day streak**: \$50-\ random bonus 🎁
- **10-day streak**: \$50-\ random bonus 🎁
- **15-day streak**: \$50-\ random bonus 🎁
- **20-day streak**: \$50-\ random bonus 🎁

🎯 **Total possible with bonuses: \$570-,370\**

### 📊 Smart Tracking System

#### Three-State Day Marking
Each day has three possible states:
- **📋 Unmarked** (Light Pink): Not yet recorded
- **✅ Completed** (Green): Task completed successfully
- **💔 Missed** (Red): Day was marked as missed

#### Sequential Marking
- You can only mark days in order - no skipping!
- Once a day is marked (completed or missed), it cannot be changed
- This enforces accountability and prevents  jumping around

#### Streak Counter
- **Active Streak**: Counts consecutive completed days
- **Automatic Reset**: Resets to 0 when you miss a day
- **Bonus Qualification**: Bonuses trigger at streaks of exactly 5, 10, 15, and 20 consecutive days
- **Rebuilding**: After a miss, you can rebuild your streak from day 1 of the new cycle

### 🎨 Cute Animal-Themed Interface
- Warm, inviting pastel color scheme (#FFF5E6 background with cozy tones)
- Friendly frog mascot emoji (🐸) throughout the interface
- Clear visual feedback with color-coded buttons
- Responsive confirmation dialogs for intentional marking

## 📖 How to Use

### Starting Your Challenge
1. Launch the app: \python task_tracker.py\
2. The main window shows all 20 days in a 5x4 grid
3. Days are displayed with their reward amounts

### Marking a Day
1. **Click on any unmarked day button**
2. A confirmation dialog will appear asking: Completed the task today? (Yes/No/Cancel)
3. **Select your choice:**
   - **Yes**: Day marked as completed (button turns green) ✅
   - **No**: Day marked as missed (button turns red) 💔
   - **Cancel**: Abort the marking (no change)

### Dashboard Stats (Right Side)
- **Total Earned 💰**: Your cumulative cash so far
- **Current Streak 🔥**: How many consecutive days completed
- **Potential Max 🎯**: Maximum you could earn finishing all remaining days

### Managing Your Progress
- **View Stats 📊**: See detailed summary of your 20-day challenge
- **Start Over 🔄**: Reset everything and begin a fresh challenge (be careful!)

### Progress Storage
Your progress is automatically saved to \	ask_progress.json\ in the same directory. Even if you close and reopen the app, your data will be there!

## 🧩 Understanding Streaks & Bonuses

### Scenario 1: Perfect Streak (No Misses)
\\\
Days 1-5:  ✅✅✅✅✅  Streak = 5 → Bonus! 🎁 (e.g., +\)
Days 6-10: ✅✅✅✅✅  Streak = 10 → Bonus! 🎁 (e.g., +\)
Days 11-15: ✅✅✅✅✅ Streak = 15 → Bonus! 🎁 (e.g., +\)
Days 16-20: ✅✅✅✅✅ Streak = 20 → Bonus! 🎁 (e.g., +\)
\\\

### Scenario 2: Streak Break and Rebuild
\\\
Days 1-5:   ✅✅✅✅✅ Streak = 5 → Bonus! 🎁 (+\)
Days 6-7:   ✅✅       Streak = 7
Day 8:      💔        Streak = 0 RESET! Bonus lost!
Days 9-13:  ✅✅✅✅✅ Streak = 5 → Bonus! 🎁 (+\) [New 5-day milestone!]
Days 14-20: ✅✅✅✅✅✅✅ Streak = 12 → Bonus at 10! 🎁 (+\)
\\\

### Scenario 3: Miss Early, Then Recover
\\\
Days 1-3:   ✅✅✅    Streak = 3
Day 4:      💔       Streak = 0 RESET
Days 5-9:   ✅✅✅✅✅ Streak = 5 → Bonus! 🎁 (+\)
\\\

## 🎯 Strategy Tips

1. **Build Momentum Early**: Getting through the first 5 days unlocks your first bonus!
2. **Mark Honestly**: The system only tracks what you mark - be truthful about your progress
3. **If You Miss a Day**: Don't give up! You can immediately start rebuilding your streak
4. **Plan Ahead**: Look at Potential Max to see your possible earnings
5. **Celebrate Milestones**: Each 5-day bonus is a big achievement 🎊

## 🔧 Technical Details

### Requirements
- Python 3.x
- tkinter (usually included with Python)

### Installation
1. Ensure Python 3.x is installed
2. No additional packages needed - tkinter comes with Python!
3. Run: \python task_tracker.py\

## 🚀 Future Enhancements

Potential additions to Froggy's Challenge:
- 🎵 Sound effects and celebratory animations
- 🏆 Achievement badges for special accomplishments
- 📈 Charts showing your earning progress over time

## 📝 License

This adorable app is created for personal use. Enjoy completing your 20-day challenge with Froggy! 🐸

---

**Remember**: The most important step is the first one. Start your 20-day challenge today and hop into success! 🎉

Good luck, and may your streak be long! 💪
