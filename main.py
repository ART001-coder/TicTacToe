import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    

def print_board(board):
    
    print("\n")
    print("     |     |     ")
    print(f"  {board[0]}  |  {board[1]}  |  {board[2]}  ")
    print("     |     |     ")
    print("-----------------")
    print("     |     |     ")
    print(f"  {board[3]}  |  {board[4]}  |  {board[5]}  ")
    print("     |     |     ")
    print("-----+-----+-----")
    print("     |     |     ")
    print(f"  {board[6]}  |  {board[7]}  |  {board[8]}  ")
    print("     |     |     ")
    print("\n")


def print_position_guide():
    
    print("\nPosition numbers:")
    print("     |     |     ")
    print("  1  |  2  |  3  ")
    print("     |     |     ")
    print("-----------------")
    print("     |     |     ")
    print("  4  |  5  |  6  ")
    print("     |     |     ")
    print("-----------------")
    print("     |     |     ")
    print("  7  |  8  |  9  ")
    print("     |     |     ")
    print("\n")

def check_winner(board):
    
    winning_combinations = [
        [0, 1, 2],  
        [0, 3, 6],  
        [0, 4, 8],  
        [3, 4, 5],  
        [1, 4, 7],  
        [2, 5, 8],  
        [6, 7, 8],  
        [2, 4, 6]   
    ]
    
    for combo in winning_combinations:
        if (board[combo[0]] == board[combo[1]] == board[combo[2]] and 
            board[combo[0]] != ' '):
            return board[combo[0]]
    
    return None

def is_board_full(board):
    return ' ' not in board 
      
def get_avail_positions(board):
    return [i for i in range(9) if board[i] == ' ']    

    
def computer_move(board):
    
    available = get_avail_positions(board)
    if (available):
        return random.choice(available)
    return None


def player_move(board):
    while (True):
        position = input("Enter your move (1-9): ")

        if (position.isdigit()):                 
            position = int(position)

            if (position >= 1):
                if (position <= 9):
                    index = position - 1       

                    if (board[index] == ' '):
                        return index           
                    else:
                        print("That position is already taken! Choose another.")
                else:
                    print("Please enter a number between 1 and 9!")
            else:
                print("Please enter a number between 1 and 9!")
        else:
            print("Invalid input! Please enter a number between 1 and 9.")


def play_game():
    
    board = [' '] * 9
    clear_screen()
    print("=" * 40)
    print("     WELCOME TO TIC-TAC-TOE!")
    print("=" * 40)
    print("\nYou are X, Computer is O")
    print_position_guide()
    
    input("Press Enter to start the game...")


    while (True):
        
        clear_screen()
        print("=" * 40)
        print("     TIC-TAC-TOE GAME")
        print("=" * 40)
        print_board(board)
        
        winner = check_winner(board)
        if (winner):
            print(f" {winner} WINS! ")
            break
        
        if (is_board_full(board)):
            print("It's a DRAW! ")
            break
        
        
        print("Your turn (X)")
        move = player_move(board)
        board[move] = 'X'
        
        
        clear_screen()
        print("=" * 40)
        print("     TIC-TAC-TOE GAME")
        print("=" * 40)
        print_board(board)
        
        winner = check_winner(board)
        if winner:
            print(f" {winner} WINS! ")
            break
        
        if is_board_full(board):
            print("It's a DRAW! ")
            break
        
        
        print("Computer is thinking...")
        import time
        time.sleep(1)
          
        comp_move = computer_move(board)
        if comp_move is not None:
            board[comp_move] = 'O'
            print(f"Computer chose position {comp_move + 1}")
            time.sleep(1) 
        
        
def main():
    
    while (True):
        play_game()
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again != 'y':
            print("\nThanks for playing! Goodbye! ")
            break
        
if __name__ == "__main__":
    main()          
           
          

        




