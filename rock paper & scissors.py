import streamlit as st
import random
import time

#initialize session state variables
if "player_score" not in st.session_state:
    st.session_state.player_score = 0
if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0
if "total_games" not in st.session_state:
    st.session_state.total_games = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "last_player_choice" not in st.session_state:
    st.session_state.last_player_choice = None
if "last_computer_choice" not in st.session_state:
    st.session_state.last_computer_choice = None
     # winner determination logic
def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return 'tie'
    elif (player_choice == 'Rock' and computer_choice == 'Scissors') or \
        (player_choice == 'paper' and computer_choice == 'Rock') or \
          (player_choice == 'Scissors' and computer_choice == 'paper'):
        return 'player'
    else:
        return 'computer'
    # computer choice generation
def get_computer_choice():
        return random.choice(['Rock', 'paper', 'Scissors'])
    # game reset function
def reset_game():
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.total_games = 0
    st.session_state.last_result = None
    st.session_state.last_player_choice = None
    st.session_state.last_computer_choice = None
# Playing a game round
def play_game(player_choice):
    computer_choice = get_computer_choice()
    result = determine_winner(player_choice, computer_choice)
# Update session state variables
    st.session_state.last_player_choice = player_choice
    st.session_state.last_computer_choice = computer_choice
    st.session_state.last_result = result
    st.session_state.total_games += 1
# Update scores based on the result
    if result == 'player':
        st.session_state.player_score += 1
    elif result == 'computer':
        st.session_state.computer_score += 1
# Streamlit app layout (titles and rules)
st.title("🎮 Rock--Paper--Scissors Game")
st.markdown("------")
with st.expander("Game Rules"):
    st.write("""
    *** How to Play: ***
    1. Rock beats Scissors
    2. Scissors beats Paper
    3. Paper beats Rock
    4. If both players choose the same item, it's a tie.
    choose your move and see if you can beat the computer!
    """)
#  scoreboard display
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Player Score", st.session_state.player_score)      
with col2:
    st.metric("Computer Score", st.session_state.computer_score)      
with col3:
    st.metric("Total Games", st.session_state.total_games)
# game buttons
st.subheader("Make your move:")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🪨Rock", use_container_width=True):
        play_game("Rock") 
        st.rerun()
with col2:
    if st.button("📄Paper", use_container_width=True):
        play_game("paper") 
        st.rerun()
with col3:
    if st.button("✂️Scissors", use_container_width=True):
        play_game("Scissors") 
        st.rerun()
# display last game result
if st.session_state.last_result is not None:
   st.markdown("------")
   st.subheader("Last Game Result:")
# show choices
col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    st.markdown(f"**You chose:** {st.session_state.last_player_choice}")
with col2:
    st.markdown("**VS**")
with col3:
    st.markdown(f"**Computer chose:** {st.session_state.last_computer_choice}")
# show result
if st.session_state.last_result == 'player':
    st.success("🎉 You won this round!")
elif st.session_state.last_result == 'computer':
    st.error("😞 You lost this round!")
else:
    st.info("🤝 It's a tie!")
# game statistics
if st.session_state.total_games > 0:
    st.markdown("------")
    st.subheader("Game Statistics:")
    win_percentage = (st.session_state.player_score / st.session_state.total_games) * 100
    computer_percentage = (st.session_state.computer_score / st.session_state.total_games) * 100
    tie_percentage = ((st.session_state.total_games - st.session_state.player_score - st.session_state.computer_score) / st.session_state.total_games) * 100
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write(f"**Win Percentage:** {win_percentage:.2f}%")
    with col2:
        st.write(f"**Computer Percentage:** {computer_percentage:.2f}%")
    with col3:
        st.write(f"**Tie Percentage:** {tie_percentage:.2f}%")
    # reset button
    if st.button("🔄 Reset Game", use_container_width=True):
        reset_game()
        st.rerun()    