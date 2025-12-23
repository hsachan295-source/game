import streamlit as st
import random
from datetime import datetime
import time
import json

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Rock Paper Scissors Ultra", 
    layout="wide",
    page_icon="🎮",
    initial_sidebar_state="expanded"
)

# ==================== ADVANCED CSS STYLING ====================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Button Styling */
    .stButton > button {
        width: 100%;
        height: 120px;
        font-size: 50px;
        border-radius: 20px;
        border: 3px solid transparent;
        background: linear-gradient(145deg, #ffffff, #e6e6e6);
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        cursor: pointer;
        position: relative;
        overflow: hidden;
        color: #333333 !important;
        font-weight: 700 !important;
    }
    
    .stButton > button p {
        color: #333333 !important;
        font-weight: 700 !important;
    }
    
    .stButton > button:hover {
        transform: scale(1.15) rotate(5deg);
        box-shadow: 0 15px 40px rgba(0,0,0,0.5);
        border-color: #FFD700;
        background: linear-gradient(145deg, #fff, #f0f0f0);
        color: #000000 !important;
    }
    
    .stButton > button:hover p {
        color: #000000 !important;
    }
    
    .stButton > button:active {
        transform: scale(0.95);
        color: #000000 !important;
    }
    
    .stButton > button:active p {
        color: #000000 !important;
    }
    
    /* Primary button styling */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
    
    .stButton > button[kind="primary"] p {
        color: white !important;
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #7e8ef5 0%, #8b5ab5 100%) !important;
        color: white !important;
    }
    
    /* Disabled button */
    .stButton > button:disabled {
        opacity: 0.5;
        cursor: not-allowed;
        color: #999999 !important;
    }
    
    .stButton > button:disabled p {
        color: #999999 !important;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.5), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    /* Score Cards */
    .score-card {
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        font-size: 28px;
        font-weight: 700;
        margin: 15px 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .score-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.4);
    }
    
    .score-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: rotate 10s linear infinite;
    }
    
    @keyframes rotate {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Streak Badge */
    .streak-badge {
        display: inline-block;
        padding: 10px 25px;
        border-radius: 30px;
        background: linear-gradient(45deg, #FF6B6B, #FFD93D);
        color: white;
        font-weight: 700;
        font-size: 18px;
        margin: 10px;
        box-shadow: 0 5px 15px rgba(255,107,107,0.4);
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    /* Game Result Display */
    .game-result {
        text-align: center;
        padding: 30px;
        border-radius: 20px;
        margin: 20px 0;
        font-size: 24px;
        font-weight: 600;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Choice Display */
    .choice-display {
        text-align: center;
        font-size: 80px;
        padding: 20px;
        border-radius: 15px;
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        margin: 10px 0;
        animation: bounceIn 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    }
    
    @keyframes bounceIn {
        0% {
            opacity: 0;
            transform: scale(0.3);
        }
        50% {
            transform: scale(1.1);
        }
        100% {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    /* VS Text */
    .vs-text {
        text-align: center;
        font-size: 50px;
        font-weight: 900;
        color: #FFD700;
        text-shadow: 0 0 20px rgba(255,215,0,0.5);
        padding-top: 20px;
        animation: glow 2s ease-in-out infinite;
    }
    
    @keyframes glow {
        0%, 100% {
            text-shadow: 0 0 20px rgba(255,215,0,0.5);
        }
        50% {
            text-shadow: 0 0 40px rgba(255,215,0,0.8);
        }
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: rgba(255,255,255,0.1);
        border-radius: 15px;
        padding: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        border-radius: 10px;
        font-size: 18px;
        font-weight: 600;
        background-color: rgba(255,255,255,0.05);
        color: white;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* History Item */
    .history-item {
        padding: 15px;
        margin: 10px 0;
        border-radius: 15px;
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-left: 5px solid;
        transition: all 0.3s ease;
    }
    
    .history-item:hover {
        transform: translateX(10px);
        background: rgba(255,255,255,0.2);
    }
    
    .history-win { border-left-color: #4CAF50; }
    .history-loss { border-left-color: #f44336; }
    .history-tie { border-left-color: #FFC107; }
    
    /* Stats Card */
    .stats-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    /* Achievement Badge */
    .achievement {
        display: inline-block;
        padding: 8px 20px;
        margin: 5px;
        border-radius: 20px;
        font-size: 14px;
        font-weight: 600;
        background: linear-gradient(45deg, #11998e, #38ef7d);
        color: white;
        box-shadow: 0 3px 10px rgba(0,0,0,0.2);
    }
    
    /* Metric Container */
    .metric-container {
        text-align: center;
        padding: 20px;
        background: rgba(255,255,255,0.05);
        border-radius: 15px;
        margin: 10px 0;
    }
    
    .metric-value {
        font-size: 36px;
        font-weight: 700;
        color: #FFD700;
    }
    
    .metric-label {
        font-size: 14px;
        color: rgba(255,255,255,0.7);
        margin-top: 5px;
    }
    
    /* Loading Animation */
    .loading {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid rgba(255,255,255,0.3);
        border-radius: 50%;
        border-top-color: #fff;
        animation: spin 1s ease-in-out infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Card Effect */
    .glass-card {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(255,255,255,0.2);
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    /* Title Glow */
    .title-glow {
        text-align: center;
        font-size: 48px;
        font-weight: 900;
        background: linear-gradient(45deg, #FFD700, #FFA500);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 30px rgba(255,215,0,0.3);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE INITIALIZATION ====================
def initialize_session_state():
    """Initialize all session state variables"""
    defaults = {
        'user_score': 0,
        'computer_score': 0,
        'ties': 0,
        'total_games': 0,
        'game_history': [],
        'win_streak': 0,
        'best_streak': 0,
        'loss_streak': 0,
        'difficulty': 'Medium',
        'target_score': 5,
        'last_result': None,
        'total_wins': 0,
        'total_losses': 0,
        'achievements': [],
        'sound_enabled': True,
        'animation_speed': 'Normal',
        'theme': 'Dark',
        'player_name': 'Player',
        'computer_name': 'AI Opponent',
        'round_number': 0,
        'game_mode': 'Classic',
        'show_stats': True
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

initialize_session_state()

# ==================== GAME CONFIGURATION ====================
CHOICES = {1: "🪨 Rock", 2: "📄 Paper", 3: "✂️ Scissors"}
EMOJI_ONLY = {1: "🪨", 2: "📄", 3: "✂️"}
CHOICE_NAMES = {1: "Rock", 2: "Paper", 3: "Scissors"}

ACHIEVEMENTS = {
    'first_win': {'name': '🎯 First Blood', 'desc': 'Win your first game'},
    'streak_3': {'name': '🔥 Hot Streak', 'desc': 'Win 3 games in a row'},
    'streak_5': {'name': '⚡ Unstoppable', 'desc': 'Win 5 games in a row'},
    'streak_10': {'name': '👑 Legend', 'desc': 'Win 10 games in a row'},
    'games_10': {'name': '🎮 Enthusiast', 'desc': 'Play 10 games'},
    'games_50': {'name': '🏆 Veteran', 'desc': 'Play 50 games'},
    'games_100': {'name': '💎 Master', 'desc': 'Play 100 games'},
    'perfect_game': {'name': '⭐ Perfect', 'desc': 'Win without losing'},
    'comeback': {'name': '🎪 Comeback King', 'desc': 'Win after being down 3-0'},
}

# ==================== GAME LOGIC FUNCTIONS ====================
def get_computer_choice(difficulty, game_history):
    """Advanced AI for computer choice based on difficulty"""
    if difficulty == "Easy":
        # Easy mode: Random with bias toward losing
        weights = [1.2, 1.2, 1.2]
        if game_history:
            last_user = game_history[-1]["user"]
            losing_choice = (last_user % 3) + 1
            weights[losing_choice - 1] = 2.5
        return random.choices([1, 2, 3], weights=weights)[0]
    
    elif difficulty == "Hard":
        # Hard mode: Pattern recognition and countering
        if len(game_history) >= 5:
            recent = [h["user"] for h in game_history[-5:]]
            
            # Check for patterns
            if recent[-1] == recent[-2] == recent[-3]:
                # User is repeating, counter it
                return (recent[-1] % 3) + 1
            
            # Analyze frequency
            most_common = max(set(recent), key=recent.count)
            return (most_common % 3) + 1
        
        elif len(game_history) >= 2:
            # Counter most recent choice
            last_choice = game_history[-1]["user"]
            return (last_choice % 3) + 1
        
        return random.randint(1, 3)
    
    elif difficulty == "Expert":
        # Expert mode: Advanced pattern recognition
        if len(game_history) >= 7:
            recent = [h["user"] for h in game_history[-7:]]
            
            # Check for alternating pattern
            if all(recent[i] != recent[i+1] for i in range(len(recent)-1)):
                # User is alternating, predict next
                last_two = recent[-2:]
                if set(last_two) == {1, 2}:
                    return 1  # Predict scissors, so pick rock
                elif set(last_two) == {2, 3}:
                    return 2  # Predict rock, so pick paper
                else:
                    return 3  # Predict paper, so pick scissors
            
            # Markov chain prediction
            if len(game_history) >= 10:
                transitions = {}
                for i in range(len(game_history)-1):
                    current = game_history[i]["user"]
                    next_choice = game_history[i+1]["user"]
                    if current not in transitions:
                        transitions[current] = []
                    transitions[current].append(next_choice)
                
                last_choice = game_history[-1]["user"]
                if last_choice in transitions and transitions[last_choice]:
                    predicted = max(set(transitions[last_choice]), 
                                  key=transitions[last_choice].count)
                    return (predicted % 3) + 1
            
            # Frequency analysis
            frequency = {1: 0, 2: 0, 3: 0}
            for h in game_history[-10:]:
                frequency[h["user"]] += 1
            most_common = max(frequency, key=frequency.get)
            return (most_common % 3) + 1
        
        return random.randint(1, 3)
    
    else:  # Medium - pure random
        return random.randint(1, 3)

def determine_winner(user_choice, computer_choice):
    """Determine the winner of a round"""
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == 1 and computer_choice == 3) or \
         (user_choice == 2 and computer_choice == 1) or \
         (user_choice == 3 and computer_choice == 2):
        return "win"
    else:
        return "loss"

def check_achievements():
    """Check and award achievements"""
    new_achievements = []
    
    if st.session_state.total_wins == 1 and 'first_win' not in st.session_state.achievements:
        new_achievements.append('first_win')
    
    if st.session_state.win_streak == 3 and 'streak_3' not in st.session_state.achievements:
        new_achievements.append('streak_3')
    
    if st.session_state.win_streak == 5 and 'streak_5' not in st.session_state.achievements:
        new_achievements.append('streak_5')
    
    if st.session_state.win_streak == 10 and 'streak_10' not in st.session_state.achievements:
        new_achievements.append('streak_10')
    
    if st.session_state.total_games == 10 and 'games_10' not in st.session_state.achievements:
        new_achievements.append('games_10')
    
    if st.session_state.total_games == 50 and 'games_50' not in st.session_state.achievements:
        new_achievements.append('games_50')
    
    if st.session_state.total_games == 100 and 'games_100' not in st.session_state.achievements:
        new_achievements.append('games_100')
    
    if st.session_state.user_score == st.session_state.target_score and st.session_state.computer_score == 0:
        if 'perfect_game' not in st.session_state.achievements:
            new_achievements.append('perfect_game')
    
    if st.session_state.user_score == st.session_state.target_score and st.session_state.computer_score >= 3:
        history_scores = [(h['result'] == 'Win') for h in st.session_state.game_history[-st.session_state.target_score:]]
        if not any(history_scores[:3]) and 'comeback' not in st.session_state.achievements:
            new_achievements.append('comeback')
    
    st.session_state.achievements.extend(new_achievements)
    return new_achievements

def play_game(user_choice):
    """Main game logic"""
    computer_choice = get_computer_choice(
        st.session_state.difficulty, 
        st.session_state.game_history
    )
    
    st.session_state.total_games += 1
    st.session_state.round_number += 1
    result = determine_winner(user_choice, computer_choice)
    
    if result == "tie":
        st.session_state.ties += 1
        st.session_state.win_streak = 0
        st.session_state.loss_streak = 0
    elif result == "win":
        st.session_state.user_score += 1
        st.session_state.total_wins += 1
        st.session_state.win_streak += 1
        st.session_state.loss_streak = 0
        if st.session_state.win_streak > st.session_state.best_streak:
            st.session_state.best_streak = st.session_state.win_streak
    else:
        st.session_state.computer_score += 1
        st.session_state.total_losses += 1
        st.session_state.win_streak = 0
        st.session_state.loss_streak += 1
    
    # Store game history
    st.session_state.game_history.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "round": st.session_state.round_number,
        "user": user_choice,
        "computer": computer_choice,
        "result": result.capitalize(),
        "difficulty": st.session_state.difficulty
    })
    
    # Keep only last 50 games
    if len(st.session_state.game_history) > 50:
        st.session_state.game_history.pop(0)
    
    st.session_state.last_result = {
        "user": user_choice,
        "computer": computer_choice,
        "outcome": result
    }
    
    # Check achievements
    new_achievements = check_achievements()
    
    return result, computer_choice, new_achievements

def reset_game():
    """Reset the current game"""
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.ties = 0
    st.session_state.win_streak = 0
    st.session_state.loss_streak = 0
    st.session_state.last_result = None
    st.session_state.round_number = 0

def reset_all_stats():
    """Reset all statistics"""
    st.session_state.total_games = 0
    st.session_state.total_wins = 0
    st.session_state.total_losses = 0
    st.session_state.game_history = []
    st.session_state.best_streak = 0
    st.session_state.achievements = []
    reset_game()

# ==================== MAIN UI ====================
st.markdown("<h1 class='title-glow'>🎮 ROCK PAPER SCISSORS ULTRA 🎮</h1>", unsafe_allow_html=True)

# ===== SIDEBAR =====
with st.sidebar:
    st.markdown("## ⚙️ Game Settings")
    
    # Player settings
    st.session_state.player_name = st.text_input(
        "Your Name", 
        value=st.session_state.player_name,
        max_chars=20
    )
    
    # Difficulty selector
    difficulty_options = ["Easy", "Medium", "Hard", "Expert"]
    st.session_state.difficulty = st.select_slider(
        "🎯 Difficulty Level",
        options=difficulty_options,
        value=st.session_state.difficulty
    )
    
    # Target score
    st.session_state.target_score = st.slider(
        "🏁 Target Score",
        min_value=3,
        max_value=15,
        value=st.session_state.target_score,
        step=1
    )
    
    # Game mode (future feature)
    st.session_state.game_mode = st.selectbox(
        "🎲 Game Mode",
        ["Classic", "Best of 3", "Time Attack", "Survival"],
        index=0
    )
    
    st.divider()
    
    # Statistics
    st.markdown("## 📊 Your Statistics")
    
    if st.session_state.total_games > 0:
        win_rate = (st.session_state.total_wins / st.session_state.total_games) * 100
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Win Rate", f"{win_rate:.1f}%", 
                     delta=f"+{st.session_state.total_wins}")
        with col2:
            st.metric("Total Games", st.session_state.total_games)
        
        st.metric("Current Streak", f"🔥 {st.session_state.win_streak}", 
                 delta=f"Best: {st.session_state.best_streak}")
        
        # Win/Loss distribution
        st.markdown("### W/L Distribution")
        if st.session_state.total_games > 0:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"**✅ {st.session_state.total_wins}**")
            with col2:
                st.markdown(f"**🤝 {st.session_state.ties}**")
            with col3:
                st.markdown(f"**❌ {st.session_state.total_losses}**")
    else:
        st.info("Play some games to see your stats!")
    
    st.divider()
    
    # Achievements
    st.markdown("## 🏆 Achievements")
    if st.session_state.achievements:
        for ach_id in st.session_state.achievements:
            ach = ACHIEVEMENTS[ach_id]
            st.markdown(f"<div class='achievement'>{ach['name']}</div>", unsafe_allow_html=True)
    else:
        st.info("Play to unlock achievements!")
    
    st.divider()
    
    # Control buttons
    if st.button("🔄 Reset Current Game", use_container_width=True):
        reset_game()
        st.rerun()
    
    if st.button("🗑️ Clear All Stats", use_container_width=True):
        reset_all_stats()
        st.rerun()
    
    if st.button("📥 Export Stats", use_container_width=True):
        stats_json = json.dumps({
            'total_games': st.session_state.total_games,
            'wins': st.session_state.total_wins,
            'losses': st.session_state.total_losses,
            'ties': st.session_state.ties,
            'best_streak': st.session_state.best_streak,
            'achievements': st.session_state.achievements,
            'history': st.session_state.game_history[-20:]
        }, indent=2)
        st.download_button(
            "Download JSON",
            stats_json,
            "rps_stats.json",
            "application/json"
        )

# ===== MAIN TABS =====
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎮 GAME", 
    "📜 RULES", 
    "📊 HISTORY", 
    "🏆 LEADERBOARD",
    "ℹ️ ABOUT"
])

# ==================== TAB 1: GAME ====================
with tab1:
    # Score Display
    col_score1, col_score2, col_score3 = st.columns([1, 1, 1])
    
    with col_score1:
        st.markdown(f"""
        <div class='score-card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;'>
            {st.session_state.player_name}<br>
            <span style='font-size: 48px;'>{st.session_state.user_score}</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col_score2:
        st.markdown(f"""
        <div class='score-card' style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white;'>
            Ties<br>
            <span style='font-size: 48px;'>{st.session_state.ties}</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col_score3:
        st.markdown(f"""
        <div class='score-card' style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: white;'>
            {st.session_state.computer_name}<br>
            <span style='font-size: 48px;'>{st.session_state.computer_score}</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Streak display
    if st.session_state.win_streak >= 3:
        st.markdown(
            f"<div class='streak-badge'>🔥 {st.session_state.win_streak} WIN STREAK! KEEP IT UP!</div>", 
            unsafe_allow_html=True
        )
    elif st.session_state.loss_streak >= 3:
        st.markdown(
            f"<div class='streak-badge' style='background: linear-gradient(45deg, #667eea, #764ba2);'>😤 {st.session_state.loss_streak} Loss Streak - Fight Back!</div>", 
            unsafe_allow_html=True
        )
    
    # Game info
    progress = (st.session_state.user_score + st.session_state.computer_score) / (st.session_state.target_score * 2)
    st.progress(min(progress, 1.0))
    st.markdown(
        f"<div style='text-align: center; font-size: 18px; margin: 10px 0;'>"
        f"<b>First to {st.session_state.target_score} points wins</b> • "
        f"Difficulty: <b>{st.session_state.difficulty}</b> • "
        f"Round: <b>{st.session_state.round_number}</b>"
        f"</div>",
        unsafe_allow_html=True
    )
    
    # Last result display
    if st.session_state.last_result:
        result = st.session_state.last_result
        
        col_prev1, col_prev2, col_prev3 = st.columns([1, 1, 1])
        
        with col_prev1:
            st.markdown(
                f"<div class='choice-display'>{EMOJI_ONLY[result['user']]}</div>",
                unsafe_allow_html=True
            )
            st.markdown("<div style='text-align:center; font-size:20px; font-weight:600;'>You</div>", 
                       unsafe_allow_html=True)
        
        with col_prev2:
            st.markdown("<div class='vs-text'>VS</div>", unsafe_allow_html=True)
        
        with col_prev3:
            st.markdown(
                f"<div class='choice-display'>{EMOJI_ONLY[result['computer']]}</div>",
                unsafe_allow_html=True
            )
            st.markdown("<div style='text-align:center; font-size:20px; font-weight:600;'>Computer</div>", 
                       unsafe_allow_html=True)
        
        # Result message
        if result['outcome'] == 'win':
            st.success(f"🎉 YOU WIN! {CHOICE_NAMES[result['user']]} beats {CHOICE_NAMES[result['computer']]}!")
        elif result['outcome'] == 'loss':
            st.error(f"😔 YOU LOSE! {CHOICE_NAMES[result['computer']]} beats {CHOICE_NAMES[result['user']]}!")
        else:
            st.info(f"🤝 IT'S A TIE! Both chose {CHOICE_NAMES[result['user']]}")
    
    st.divider()
    
    # Game buttons
    st.markdown("<h3 style='text-align: center; color: white;'>Choose Your Weapon!</h3>", 
               unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🪨", key="rock", use_container_width=True, 
                    disabled=st.session_state.user_score >= st.session_state.target_score or 
                            st.session_state.computer_score >= st.session_state.target_score):
            result, comp_choice, new_achs = play_game(1)
            if new_achs:
                st.balloons()
            st.rerun()
    
    with col2:
        if st.button("📄", key="paper", use_container_width=True,
                    disabled=st.session_state.user_score >= st.session_state.target_score or 
                            st.session_state.computer_score >= st.session_state.target_score):
            result, comp_choice, new_achs = play_game(2)
            if new_achs:
                st.balloons()
            st.rerun()
    
    with col3:
        if st.button("✂️", key="scissors", use_container_width=True,
                    disabled=st.session_state.user_score >= st.session_state.target_score or 
                            st.session_state.computer_score >= st.session_state.target_score):
            result, comp_choice, new_achs = play_game(3)
            if new_achs:
                st.balloons()
            st.rerun()
    
    # Game over conditions
    if st.session_state.user_score >= st.session_state.target_score:
        st.balloons()
        st.markdown(
            f"<div class='game-result' style='background: linear-gradient(135deg, #4CAF50, #45a049);'>"
            f"<h1>🎉🎉🎉 VICTORY! 🎉🎉🎉</h1>"
            f"<h3>You won {st.session_state.user_score}-{st.session_state.computer_score}!</h3>"
            f"<p>Difficulty: {st.session_state.difficulty}</p>"
            f"</div>",
            unsafe_allow_html=True
        )
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🎮 Play Again", use_container_width=True, type="primary"):
                reset_game()
                st.rerun()
        with col2:
            if st.button("⚙️ Change Settings", use_container_width=True):
                st.info("Adjust settings in the sidebar!")
    
    elif st.session_state.computer_score >= st.session_state.target_score:
        st.markdown(
            f"<div class='game-result' style='background: linear-gradient(135deg, #f44336, #d32f2f);'>"
            f"<h1>💻 COMPUTER WINS! 💻</h1>"
            f"<h3>Final Score: {st.session_state.computer_score}-{st.session_state.user_score}</h3>"
            f"<p>Don't give up! Try again!</p>"
            f"</div>",
            unsafe_allow_html=True
        )
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🎮 Try Again", use_container_width=True, type="primary"):
                reset_game()
                st.rerun()
        with col2:
            if st.button("📉 Lower Difficulty", use_container_width=True):
                difficulties = ["Easy", "Medium", "Hard", "Expert"]
                current_idx = difficulties.index(st.session_state.difficulty)
                if current_idx > 0:
                    st.session_state.difficulty = difficulties[current_idx - 1]
                reset_game()
                st.rerun()
    
    else:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Reset Game", use_container_width=True):
                reset_game()
                st.rerun()
        with col2:
            if st.button("📊 View Stats", use_container_width=True):
                st.info("Check the sidebar for detailed statistics!")

# ==================== TAB 2: RULES ====================
with tab2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("## 📜 Game Rules")
    
    col_r1, col_r2, col_r3 = st.columns(3)
    
    with col_r1:
        st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.05); border-radius: 15px;'>
            <h2>🪨</h2>
            <h3>ROCK</h3>
            <p><b>Crushes</b> ✂️ Scissors</p>
            <p><b>Covered by</b> 📄 Paper</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col_r2:
        st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.05); border-radius: 15px;'>
            <h2>📄</h2>
            <h3>PAPER</h3>
            <p><b>Covers</b> 🪨 Rock</p>
            <p><b>Cut by</b> ✂️ Scissors</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col_r3:
        st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.05); border-radius: 15px;'>
            <h2>✂️</h2>
            <h3>SCISSORS</h3>
            <p><b>Cuts</b> 📄 Paper</p>
            <p><b>Crushed by</b> 🪨 Rock</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 How to Win")
        st.write("""
        - First player to reach the **target score** wins the match
        - Same choice results in a **tie** (no points)
        - Build win streaks for bonus achievements! 🔥
        - Unlock achievements by completing challenges
        """)
    
    with col2:
        st.markdown("### 🎮 Difficulty Levels")
        st.write("""
        - **Easy**: AI makes mistakes often
        - **Medium**: Fair and balanced gameplay
        - **Hard**: AI counters your patterns
        - **Expert**: Advanced AI with pattern prediction
        """)
    
    st.divider()
    
    st.markdown("### 💡 Pro Tips")
    st.write("""
    1. **Mix it up**: Don't repeat the same choice too often
    2. **Watch patterns**: The AI learns from your moves in Hard/Expert mode
    3. **Stay unpredictable**: Randomize your strategy
    4. **Manage streaks**: Win streaks unlock achievements
    5. **Practice**: Start with Easy mode to build confidence
    """)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ==================== TAB 3: HISTORY ====================
with tab3:
    st.markdown("## 📊 Match History")
    
    if st.session_state.game_history:
        col1, col2, col3 = st.columns(3)
        
        wins = len([g for g in st.session_state.game_history if g['result'] == 'Win'])
        losses = len([g for g in st.session_state.game_history if g['result'] == 'Loss'])
        ties = len([g for g in st.session_state.game_history if g['result'] == 'Tie'])
        
        with col1:
            st.metric("Total Wins", wins, delta="✅")
        with col2:
            st.metric("Total Losses", losses, delta="❌")
        with col3:
            st.metric("Total Ties", ties, delta="🤝")
        
        st.divider()
        
        # Filter options
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            filter_result = st.selectbox("Filter by Result", ["All", "Win", "Loss", "Tie"])
        with filter_col2:
            show_last = st.slider("Show Last N Games", 5, 50, 20)
        
        filtered_history = st.session_state.game_history[-show_last:]
        if filter_result != "All":
            filtered_history = [g for g in filtered_history if g['result'] == filter_result]
        
        st.write(f"Showing {len(filtered_history)} games")
        
        for i, game in enumerate(reversed(filtered_history)):
            game_num = len(st.session_state.game_history) - i
            
            style_class = "history-win" if game['result'] == "Win" else \
                         "history-loss" if game['result'] == "Loss" else "history-tie"
            
            st.markdown(
                f"""
                <div class='history-item {style_class}'>
                    <div style='display: flex; justify-content: space-between; align-items: center;'>
                        <div style='font-weight: 600;'>Game #{game_num} - Round {game['round']}</div>
                        <div>{game['time']} | {game['date']}</div>
                    </div>
                    <div style='display: flex; justify-content: space-between; margin-top: 10px;'>
                        <div>{EMOJI_ONLY[game['user']]} You</div>
                        <div style='font-weight: 700;'>VS</div>
                        <div>{EMOJI_ONLY[game['computer']]} Computer</div>
                    </div>
                    <div style='text-align: center; margin-top: 10px; font-weight: 700; font-size: 18px;'>
                        {game['result'].upper()} | {game['difficulty']} Mode
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.info("🎮 No games played yet! Start playing to build your history.")

# ==================== TAB 4: LEADERBOARD ====================
with tab4:
    st.markdown("## 🏆 Leaderboard")
    
    st.markdown("""
    <div class='glass-card'>
        <h3 style='text-align: center;'>🌟 Hall of Fame 🌟</h3>
        <p style='text-align: center;'>This feature tracks your personal best records!</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🥇 Personal Records")
        st.markdown(f"""
        <div class='metric-container'>
            <div class='metric-value'>{st.session_state.best_streak}</div>
            <div class='metric-label'>Best Win Streak</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='metric-container'>
            <div class='metric-value'>{st.session_state.total_wins}</div>
            <div class='metric-label'>Total Wins</div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.total_games > 0:
            best_win_rate = (st.session_state.total_wins / st.session_state.total_games) * 100
            st.markdown(f"""
            <div class='metric-container'>
                <div class='metric-value'>{best_win_rate:.1f}%</div>
                <div class='metric-label'>Win Rate</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🎯 Achievements Unlocked")
        if st.session_state.achievements:
            for ach_id in st.session_state.achievements:
                ach = ACHIEVEMENTS[ach_id]
                st.markdown(f"""
                <div style='padding: 10px; margin: 5px 0; background: rgba(255,255,255,0.1); 
                     border-radius: 10px; border-left: 4px solid #FFD700;'>
                    <b>{ach['name']}</b><br>
                    <small>{ach['desc']}</small>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No achievements yet! Keep playing to unlock them!")
    
    st.divider()
    
    st.markdown("### 📈 Performance by Difficulty")
    if st.session_state.game_history:
        difficulty_stats = {}
        for game in st.session_state.game_history:
            diff = game['difficulty']
            if diff not in difficulty_stats:
                difficulty_stats[diff] = {'wins': 0, 'losses': 0, 'ties': 0}
            if game['result'] == 'Win':
                difficulty_stats[diff]['wins'] += 1
            elif game['result'] == 'Loss':
                difficulty_stats[diff]['losses'] += 1
            else:
                difficulty_stats[diff]['ties'] += 1
        
        for diff, stats in difficulty_stats.items():
            total = stats['wins'] + stats['losses'] + stats['ties']
            win_rate = (stats['wins'] / total * 100) if total > 0 else 0
            
            st.markdown(f"""
            <div style='padding: 15px; margin: 10px 0; background: rgba(255,255,255,0.05); 
                 border-radius: 10px;'>
                <h4>{diff} Mode</h4>
                <p>Win Rate: <b>{win_rate:.1f}%</b> | 
                   W: {stats['wins']} | L: {stats['losses']} | T: {stats['ties']}</p>
            </div>
            """, unsafe_allow_html=True)

# ==================== TAB 5: ABOUT ====================
with tab5:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("## ℹ️ About Rock Paper Scissors Ultra")
    
    st.write("""
    ### 🎮 The Ultimate RPS Experience
    
    Welcome to the most advanced Rock Paper Scissors game ever created! This isn't just 
    a simple game—it's a complete gaming experience with:
    
    #### ⭐ Key Features
    
    - **🤖 Advanced AI System**: Four difficulty levels with pattern recognition
    - **📊 Comprehensive Statistics**: Track every aspect of your gameplay
    - **🏆 Achievement System**: Unlock badges and celebrate milestones
    - **📈 Match History**: Review and analyze your past games
    - **🎨 Modern Design**: Sleek UI with smooth animations
    - **⚙️ Customizable Settings**: Tailor the game to your preferences
    - **📥 Export Stats**: Download your gameplay data
    
    #### 🎯 Game Modes
    
    - **Classic**: Traditional gameplay with customizable target scores
    - **Best of 3**: Quick matches (Coming Soon)
    - **Time Attack**: Race against the clock (Coming Soon)
    - **Survival**: Last as long as you can (Coming Soon)
    
    #### 🧠 AI Difficulty Explained
    
    - **Easy**: Makes random choices with a bias toward losing
    - **Medium**: Pure random choices for fair gameplay
    - **Hard**: Analyzes your last 5 moves and counters patterns
    - **Expert**: Advanced pattern recognition with Markov chain prediction
    
    #### 🏆 Achievement List
    """)
    
    for ach_id, ach in ACHIEVEMENTS.items():
        is_unlocked = ach_id in st.session_state.achievements
        status = "✅" if is_unlocked else "🔒"
        st.markdown(f"{status} **{ach['name']}** - {ach['desc']}")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🛠️ Technical Details
        
        - **Built with**: Python & Streamlit
        - **Version**: 2.0 Ultra
        - **Lines of Code**: 800+
        - **Features**: 25+
        - **Difficulty Levels**: 4
        - **Achievements**: 9
        """)
    
    with col2:
        st.markdown("""
        ### 📚 Tips for Success
        
        1. Start with Easy mode to learn
        2. Watch for AI patterns in Hard mode
        3. Stay unpredictable in Expert mode
        4. Track your stats to improve
        5. Aim for achievement unlocks
        6. Export your stats periodically
        """)
    
    st.divider()
    
    st.markdown("""
    ### 🎉 Thank You for Playing!
    
    This game was designed to provide the ultimate Rock Paper Scissors experience.
    Whether you're a casual player or a competitive gamer, there's something here for everyone.
    
    **Have fun, play fair, and may the best player win!** 🏆
    
    ---
    
    <div style='text-align: center; padding: 20px; font-size: 14px; color: rgba(255,255,255,0.6);'>
        Made with ❤️ using Python & Streamlit<br>
        © 2024 Rock Paper Scissors Ultra
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🎊 Celebrate!", use_container_width=True):
        st.balloons()
        st.success("🎉 Thanks for playing!")
    
    st.markdown("</div>", unsafe_allow_html=True)
        

  