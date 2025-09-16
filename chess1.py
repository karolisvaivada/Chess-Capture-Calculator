from typing import List, Dict, Tuple, Optional

PIECE_SYMBOLS = {
    'white': {
        'pawn': '♟',  # White pawn
        'king': '♚'   # White king
    },
    'black': {
        'pawn': '♙',   # Black pawn
        'rook': '♖',   # Black rook
        'knight': '♘',  # Black knight
        'bishop': '♗',  # Black bishop
        'queen': '♕',  # Black queen
        'king': '♔'    # Black king
    }
}


def create_empty_board() -> List[List[str]]:
    """Create an empty 8x8 chess board."""
    return [['.' for _ in range(8)] for _ in range(8)]


def print_board(board: List[List[str]]) -> None:
    """Print the chess board with borders and coordinates."""
    print("\n     a  b  c  d  e  f  g  h")
    print("   +------------------------+")

    for y in range(7, -1, -1):
        print(f" {y + 1} |", end="")
        for x in range(8):
            print(f" {board[y][x]} ", end="")
        print(f"| {y + 1}")

    print("   +------------------------+")
    print("     a  b  c  d  e  f  g  h")


def is_valid_position(pos: str) -> bool:
    """Check if a chess position is valid (e.g., 'a1')."""
    return (len(pos) == 2 and
            pos[0].lower() in 'abcdefgh' and
            pos[1] in '12345678')


def position_to_indices(pos: str) -> Tuple[int, int]:
    """Convert chess position to board indices (e.g., 'a1' -> (0, 0))."""
    x = ord(pos[0].lower()) - ord('a')
    y = int(pos[1]) - 1
    return y, x


def indices_to_position(y: int, x: int) -> str:
    """Convert board indices to chess position (e.g., (0, 0) -> 'a1')."""
    return f"{chr(x + ord('a'))}{y + 1}"


def place_piece(
    board: List[List[str]], 
    piece_type: str, 
    color: str, 
    pos: str
) -> None:
    """Place a piece on the board at the given position."""
    y, x = position_to_indices(pos)
    board[y][x] = PIECE_SYMBOLS[color][piece_type]


def get_white_piece() -> Dict[str, str]:
    """Prompt user for a white piece (pawn or king) and validate input."""
    while True:
        print("\nEnter white piece (pawn or king) and position (e.g., 'king e1'):")
        user_input = input("> ").strip().lower()

        try:
            piece, pos = user_input.split()

            if piece not in ['pawn', 'king']:
                print("Error: White piece must be 'pawn' or 'king'")
                continue

            if not is_valid_position(pos):
                print("Error: Position must be like 'a1' to 'h8'")
                continue

            return {
                'piece': piece,
                'pos': pos,
                'color': 'white'
            }

        except ValueError:
            print("Error: Please enter in format 'piece position'")


def get_black_pieces(
    board: List[List[str]], 
    white_pos: str
) -> List[Dict[str, str]]:
    """Prompt user to add black pieces with standard chess limits."""
    black_pieces = []
    piece_limits = {
        'king': 1,
        'queen': 1,
        'rook': 2,
        'bishop': 2,
        'knight': 2,
        'pawn': 8
    }
    piece_counts = {piece: 0 for piece in piece_limits}

    print("\nNow add black pieces. Enter 'done' when finished:")
    print("Standard limits: 1 king, 1 queen, 2 rooks, 2 bishops, 2 knights, 8 pawns")

    while True:
        print(f"\nBlack pieces placed: {len(black_pieces)}")
        print("Current counts:")
        for piece, count in piece_counts.items():
            print(f"- {piece}: {count}/{piece_limits[piece]}")

        user_input = input("Enter 'done' or piece and position (e.g., 'pawn a7'): ").strip().lower()

        if user_input == 'done':
            if len(black_pieces) < 1:
                print("Error: You must add at least 1 black piece")
                continue
            if piece_counts['king'] == 0:
                print("Error: You must add 1 black king")
                continue
            break

        try:
            piece, pos = user_input.split()

            if piece not in PIECE_SYMBOLS['black']:
                print(f"Error: Black piece must be one of: {list(PIECE_SYMBOLS['black'].keys())}")
                continue

            if piece_counts[piece] >= piece_limits[piece]:
                print(f"Error: Cannot add more than {piece_limits[piece]} {piece}s")
                continue

            if not is_valid_position(pos):
                print("Error: Position must be like 'a1' to 'h8'")
                continue

            y, x = position_to_indices(pos)
            if board[y][x] != '.' or pos == white_pos:
                print("Error: Position already occupied")
                continue

            place_piece(board, piece, 'black', pos)
            black_pieces.append({'piece': piece, 'pos': pos})
            piece_counts[piece] += 1
            print(f"Added black {piece} at {pos}")

            print_board(board)

        except ValueError:
            print("Error: Please enter in format 'piece position'")

    return black_pieces


def get_pawn_captures(pawn_pos: str, board: List[List[str]]) -> List[str]:
    """Calculate possible captures for a pawn."""
    y, x = position_to_indices(pawn_pos)
    captures = []

    for dx in [-1, 1]:  # Left and right diagonals
        new_x = x + dx
        new_y = y - 1   # Move up one rank
        if 0 <= new_x < 8 and 0 <= new_y < 8:
            if board[new_y][new_x] in PIECE_SYMBOLS['black'].values():
                captures.append(indices_to_position(new_y, new_x))

    return captures


def get_king_captures(king_pos: str, board: List[List[str]]) -> List[str]:
    """Calculate possible captures for a king."""
    y, x = position_to_indices(king_pos)
    captures = []

    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dy == 0 and dx == 0:
                continue  # Skip current position

            new_y, new_x = y + dy, x + dx
            if 0 <= new_y < 8 and 0 <= new_x < 8:
                if board[new_y][new_x] in PIECE_SYMBOLS['black'].values():
                    captures.append(indices_to_position(new_y, new_x))

    return captures


def main() -> None:
    """Run the chess capture calculator."""
    print("\nCHESS CAPTURE CALCULATOR")
    print("========================")
    print("Place your white piece (pawn or king),")
    print("then add black pieces to see captures.")

    # 1. Get and place white piece
    white = get_white_piece()
    board = create_empty_board()
    place_piece(board, white['piece'], 'white', white['pos'])

    print("\nWhite piece placed:")
    print_board(board)

    # 2. Get and place black pieces
    black_pieces = get_black_pieces(board, white['pos'])

    # 3. Calculate and show captures
    if white['piece'] == 'pawn':
        captures = get_pawn_captures(white['pos'], board)
    else:  # king
        captures = get_king_captures(white['pos'], board)

    # 4. Display results
    print("\nRESULTS:")
    print(f"White {white['piece']} at {white['pos']} can capture:")
    if captures:
        for pos in captures:
            for piece in black_pieces:
                if piece['pos'] == pos:
                    print(f"- {piece['piece']} at {pos}")
                    break
    else:
        print("No black pieces can be captured")


if __name__ == "__main__":
    main()
