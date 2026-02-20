import streamlit as st
import json
import os
from datetime import datetime
import random

# Page config
st.set_page_config(
    page_title="🐸 可可's 20-Day Challenge",
    page_icon="🐸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #FFF5E6;
    }
    .header-container {
        background: linear-gradient(135deg, #8B7355 0%, #A0826D 100%);
        padding: 30px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .header-text {
        color: white;
        text-align: center;
    }
    .stats-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    .day-button {
        padding: 15px;
        border-radius: 8px;
        border: none;
        cursor: pointer;
        font-weight: bold;
        transition: all 0.3s;
    }
    .day-completed {
        background-color: #52B788;
        color: white;
    }
    .day-missed {
        background-color: #D62828;
        color: white;
    }
    .day-unmarked {
        background-color: #D9D9D9;
        color: #2F2F2F;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'loaded' not in st.session_state:
    st.session_state.loaded = False
    st.session_state.data = None
    st.session_state.message = None
    st.session_state.message_type = None

# Data management functions
DATA_FILE = "task_progress.json"

def load_data():
    """Load progress from file or initialize new data"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            # Ensure new fields exist for backwards compatibility
            if "current_streak" not in data:
                data["current_streak"] = 0
            if "streak_bonuses_awarded" not in data:
                data["streak_bonuses_awarded"] = [False, False, False, False]
            if "streak_bonus_amounts" not in data:
                data["streak_bonus_amounts"] = [0, 0, 0, 0]
            # Convert old True/False to new 0/1/-1 system
            if data["completed_days"] and isinstance(data["completed_days"][0], bool):
                data["completed_days"] = [1 if x else 0 for x in data["completed_days"]]
    else:
        data = {
            "completed_days": [0] * 20,  # 0=not marked, 1=completed, -1=missed
            "current_streak": 0,
            "total_earned": 0,
            "bonuses_earned": 0,
            "bonus_count": 0,
            "streak_bonuses_awarded": [False, False, False, False],
            "streak_bonus_amounts": [0, 0, 0, 0]
        }
        save_data(data)
    return data

def save_data(data):
    """Save progress to file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

# Reward tiers
REWARD_TIERS = {
    range(1, 2): 10,
    range(2, 4): 20,
    range(4, 8): 25,
    range(8, 15): 30,
    range(15, 20): 40,
    range(20, 21): 50
}

BONUS_DAYS = [5, 10, 15, 20]
BONUS_AMOUNT = (50, 300)

def get_day_reward(day_num):
    """Get reward for a specific day (1-indexed)"""
    for tier_range, amount in REWARD_TIERS.items():
        if day_num in tier_range:
            return amount
    return 0

def calculate_current_streak(completed_days):
    """Calculate streak: consecutive 1s from either start or after the last -1"""
    last_missed = -1
    for i in range(19, -1, -1):
        if completed_days[i] == -1:
            last_missed = i
            break
    
    start_pos = last_missed + 1
    streak = 0
    for i in range(start_pos, 20):
        if completed_days[i] == 1:
            streak += 1
        else:
            break
    
    return streak

def calculate_earned_reward(data):
    """Calculate reward based on current streak reaching multiples of 5"""
    streak = data["current_streak"]
    bonus_reward = 0
    
    milestone_index = -1
    if streak == 5:
        milestone_index = 0
    elif streak == 10:
        milestone_index = 1
    elif streak == 15:
        milestone_index = 2
    elif streak == 20:
        milestone_index = 3
    
    if milestone_index >= 0 and not data["streak_bonuses_awarded"][milestone_index]:
        bonus_reward = random.randint(BONUS_AMOUNT[0], BONUS_AMOUNT[1])
        data["streak_bonuses_awarded"][milestone_index] = True
        data["streak_bonus_amounts"][milestone_index] = bonus_reward
        data["bonuses_earned"] += bonus_reward
        data["bonus_count"] += 1
    
    return bonus_reward

def recalculate_totals(data):
    """Recalculate all totals from scratch"""
    data["total_earned"] = 0
    
    for i in range(20):
        if data["completed_days"][i] == 1:
            daily_reward = get_day_reward(i + 1)
            data["total_earned"] += daily_reward
    
    for i in range(4):
        if data["streak_bonus_amounts"][i] > 0:
            data["total_earned"] += data["streak_bonus_amounts"][i]

def toggle_day(day_idx, completed, data):
    """Mark day as completed or missed"""
    day_num = day_idx + 1
    
    # Check if day is already marked
    if data["completed_days"][day_idx] != 0:
        st.session_state.message = f"⚠️ Day {day_num} has already been marked. Cannot update once set."
        st.session_state.message_type = "warning"
        return False
    
    # Check if all previous days are marked
    for i in range(day_idx):
        if data["completed_days"][i] == 0:
            st.session_state.message = f"⚠️ Day {i + 1} is not yet marked. Please mark all previous days first."
            st.session_state.message_type = "warning"
            return False
    
    old_streak = data["current_streak"]
    
    if completed:
        data["completed_days"][day_idx] = 1
    else:
        data["completed_days"][day_idx] = -1
        data["streak_bonuses_awarded"] = [False, False, False, False]
        data["streak_bonus_amounts"] = [0, 0, 0, 0]
    
    new_streak = calculate_current_streak(data["completed_days"])
    data["current_streak"] = new_streak
    
    bonus_reward = 0
    if completed and new_streak > old_streak:
        bonus_reward = calculate_earned_reward(data)
    
    recalculate_totals(data)
    
    if not completed:
        st.session_state.message = f"💔 Day {day_num} marked as missed. Your streak has been reset to 0."
        st.session_state.message_type = "warning"
    elif bonus_reward > 0:
        st.session_state.message = f"🎉 Streak of {data['current_streak']} Days! Bonus Reward: ${bonus_reward}"
        st.session_state.message_type = "success"
    else:
        st.session_state.message = f"✅ Day {day_num} marked as completed!"
        st.session_state.message_type = "success"
    
    save_data(data)
    return True

# Load data
if not st.session_state.loaded:
    st.session_state.data = load_data()
    st.session_state.loaded = True

data = st.session_state.data

# Header
st.markdown("""
    <div class="header-container">
        <h1 class="header-text">🐸 可可's 20-DAY CHALLENGE 🐸</h1>
        <p class="header-text" style="font-size: 18px; margin: 0;">Hop into Success! Complete Your Daily Tasks 🎉</p>
    </div>
""", unsafe_allow_html=True)

# Display persistent message if one exists
if st.session_state.message:
    if st.session_state.message_type == "success":
        st.success(st.session_state.message)
    elif st.session_state.message_type == "warning":
        st.warning(st.session_state.message)
    # Clear message after display
    st.session_state.message = None
    st.session_state.message_type = None

# Stats Section
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Total Earned", f"${data['total_earned']}", border=True)

with col2:
    st.metric("🔥 Current Streak", str(data['current_streak']), border=True)

with col3:
    # Calculate potential max
    remaining_earned = 0
    for i in range(data["current_streak"], 20):
        remaining_earned += get_day_reward(i + 1)
    
    remaining_bonuses = 0
    for idx, milestone in enumerate(BONUS_DAYS):
        if not data["streak_bonuses_awarded"][idx]:
            remaining_bonuses += BONUS_AMOUNT[1]
    
    potential_max = remaining_earned + remaining_bonuses
    st.metric("⭐ Potential Max", f"${potential_max}", border=True)

st.divider()

# Days Grid heading
st.subheader("🎯 Your 20-Day Journey 🎯")

# Custom CSS for day boxes
st.markdown("""
<style>
.day-box {
    border: 3px solid #8B7355;
    border-radius: 12px;
    padding: 15px;
    margin: 8px;
    text-align: center;
    background: white;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    transition: all 0.3s ease;
}

.day-box:hover {
    box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    transform: translateY(-2px);
}

.day-box-header {
    font-size: 18px;
    font-weight: bold;
    color: #8B7355;
    margin-bottom: 8px;
}

.day-box-reward {
    font-size: 14px;
    color: #666;
    margin-bottom: 12px;
}

.day-box-completed {
    background: linear-gradient(135deg, #52B788 0%, #40916C 100%);
    border-color: #2D6A4F;
    color: white;
}

.day-box-completed .day-box-header,
.day-box-completed .day-box-reward {
    color: white;
}

.day-box-missed {
    background: linear-gradient(135deg, #D62828 0%, #BB1C1C 100%);
    border-color: #7A0E0E;
    color: white;
}

.day-box-missed .day-box-header,
.day-box-missed .day-box-reward {
    color: white;
}

.day-buttons-container {
    display: flex;
    gap: 8px;
    justify-content: center;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# Create grid of day boxes (5 columns, 4 rows)
for row in range(4):
    cols = st.columns(5, gap="small")
    for col_idx, col in enumerate(cols):
        day_idx = row * 5 + col_idx
        day_num = day_idx + 1
        reward = get_day_reward(day_num)
        status = data["completed_days"][day_idx]
        
        with col:
            if status == 1:
                # Completed day
                st.markdown(f"""
                <div class="day-box day-box-completed">
                    <div class="day-box-header">Day {day_num} ✅</div>
                    <div class="day-box-reward">🎉 Completed!</div>
                    <div style="font-size: 20px; font-weight: bold;">+${reward}</div>
                </div>
                """, unsafe_allow_html=True)
            elif status == -1:
                # Missed day
                st.markdown(f"""
                <div class="day-box day-box-missed">
                    <div class="day-box-header">Day {day_num} 💔</div>
                    <div class="day-box-reward">Missed</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                # Unmarked day
                st.markdown(f"""
                <div class="day-box">
                    <div class="day-box-header">Day {day_num}</div>
                    <div class="day-box-reward">Reward: ${reward}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Buttons inside the box
                btn_col1, btn_col2 = st.columns(2, gap="small")
                with btn_col1:
                    if st.button("✅ Complete", key=f"complete_{day_num}", use_container_width=True):
                        if toggle_day(day_idx, True, data):
                            st.session_state.data = data
                            st.rerun()
                with btn_col2:
                    if st.button("❌ Missed", key=f"miss_{day_num}", use_container_width=True):
                        if toggle_day(day_idx, False, data):
                            st.session_state.data = data
                            st.rerun()

st.divider()

# Action Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("📊 View Stats", use_container_width=True):
        completed_count = sum(1 for x in data["completed_days"] if x == 1)
        missed_count = sum(1 for x in data["completed_days"] if x == -1)
        streak = data["current_streak"]
        avg_bonus = data['bonuses_earned'] // max(1, data['bonus_count']) if data['bonus_count'] > 0 else 0
        
        st.info(f"""
        **Task Tracker Statistics**
        
        - **Total Earned:** ${data['total_earned']}
        - **Days Completed:** {completed_count}/20
        - **Days Missed:** {missed_count}/20
        - **Consecutive Days Streak:** {streak}
        - **Bonuses Earned:** {data['bonus_count']} × ${avg_bonus} avg
        - **Total from Bonuses:** ${data['bonuses_earned']}
        """)

with col2:
    if st.button("🔄 Start Over (Reset All)", use_container_width=True, type="secondary"):
        if st.session_state.get('confirm_reset', False):
            data = {
                "completed_days": [0] * 20,
                "current_streak": 0,
                "total_earned": 0,
                "bonuses_earned": 0,
                "bonus_count": 0,
                "streak_bonuses_awarded": [False, False, False, False],
                "streak_bonus_amounts": [0, 0, 0, 0]
            }
            save_data(data)
            st.session_state.data = data
            st.session_state.confirm_reset = False
            st.session_state.message = "✅ All progress has been reset!"
            st.session_state.message_type = "success"
            st.rerun()
        else:
            st.session_state.confirm_reset = True
            st.session_state.message = "⚠️ Click again to confirm reset. This cannot be undone!"
            st.session_state.message_type = "warning"
            st.rerun()

st.divider()

# Info section
st.markdown("""
### 🌟 How It Works

- **Mark days in order**: You can only mark days sequentially - no skipping!
- **Three states**: 
  - ✅ Completed (Green) - Day task completed
  - 💔 Missed (Red) - Day task missed
  - 📋 Unmarked (Grey) - Not yet marked
- **Streak system**: Consecutive completed days build your streak
- **Bonuses**: Earn streak bonuses at 5, 10, 15, and 20 consecutive days
- **Auto-save**: Your progress is automatically saved

### 💰 Reward Tiers

| Days | Daily Reward |
|------|-------------|
| Day 1 | $10 |
| Days 2-3 | $20 |
| Days 4-7 | $25 |
| Days 8-14 | $30 |
| Days 15-19 | $40 |
| Day 20 | $50 |

**Total possible: $610 - $1,810** (with streak bonuses)
""")
