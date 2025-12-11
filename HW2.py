def get_input(filename = 'input.txt'):
    
    with open(filename) as f:
        
        lines = f.read().splitlines()
        #0 
        colour = lines[0]
        #1 
        time_left =  float(lines[1].strip())
        #2 
        l2 = lines[2].strip().split(',')
        A_captures, B_captures =  int(l2[0]), int(l2[1])
        #3-22
        board = []
        for n in range(3, 22):
            row = [*lines[n].strip()]
            # print(row)
            board = []
        for n in range(3, 22):
            row = [*lines[n].strip()]
            # print(row)
            board.append(row)

        print(colour)
        print(time_left)
        print(A_captures, B_captures)
        print(board)
        
    return colour, time_left, A_captures, B_captures, board


def make_move(self, row, col):
    if self.board[row][col] != EMPTY:
        # The specified position is already occupied
        return False
        
    # Make the move
    self.board[row][col] = self.current_player
    
    # Update the stone counts and captures
    if self.current_player == BLACK:
        self.num_black_stones += 1
    else:
        self.num_white_stones += 1
    
    captures = self.check_captures(row, col)
    
    if self.current_player == BLACK:
        self.black_captures += len(captures)
    else:
        self.white_captures += len(captures)
    
    # Check for a win
    if self.check_win():
        return True
    
    # Switch to the other player
    self.current_player = WHITE if self.current_player == BLACK else BLACK
    return False


def check_captures(self, row, col):
    captures = []
    opponent = BLACK if self.current_player == WHITE else WHITE
    
    # Check for captures horizontally
    if col >= 2 and self.board[row][col-2:col] == [opponent, opponent, self.current_player]:
        captures += [(row, col-1)]
    if col <= self.size-3 and self.board[row][col+1:col+3] == [self.current_player, opponent, opponent]:
        captures += [(row, col+2)]
    
    # Check for captures vertically
    if row >= 2 and self.board[row-2:row][col] == [opponent, opponent, self.current_player]:
        captures += [(row-1, col)]
    if row <= self.size-3 and self.board[row+1:row+3][col] == [self.current_player, opponent, opponent]:
        captures += [(row+2, col)]
    
    # Check for captures diagonally
    if row >= 2 and col >= 2 and self.board[row-2:row][col-2:col] == [opponent, opponent, self.current_player]:
        captures += [(row-1, col-1)]
    if row <= self.size-3 and col <= self.size-3 and self.board[row+1:row+3][col+1:col+3] == [self.current_player, opponent, opponent]:
        captures += [(row+2, col+2)]
    if row >= 2 and col <= self.size-3 and self.board[row-2:row][col+1:col+3] == [opponent, opponent, self.current_player]:
        captures += [(row-1, col+1)]
    if row <= self.size-3 and col >= 2 and self.board[row+1:row+3][col-2:col] == [self.current_player, opponent, opponent]:
        captures += [(row+2, col-1)]
    
    # Remove duplicates from the capture list
    captures = list(set(captures))
    
    # Remove the captured stones from the board
    for r, c in captures:
        self.board[r][c] = EMPTY
    
    return captures




if _name_ == '_main_':
    
    start_time = time.time()
    # read input.txt
    colour, time_left, A_captures, B_captures, board = get_input('input.txt')
    # pprint.pprint(board)
    print(f'Time taken: {time.time() - start_time} seconds')






    
    