import sys
import math


def main() -> None:

    print("=== Game Coordinate System ===")

    if len(sys.argv) == 4:
        try:
            gps: tuple[int, ...] = tuple(int(arg) for arg in sys.argv[1:])
        except ValueError as e:
            print("Error parsing coordinates:", e)
            print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")
            return
    else:
        gps: tuple[int, int, int] = (10, 20, 5)
    print(f"\nPosition created: {gps}")
    start: tuple[int, int, int] = (0, 0, 0)
    dist: float = math.sqrt((gps[0]-start[0])**2 +
                            (gps[1]-start[1])**2 + (gps[2]-start[2])**2)
    print(f"Distance between {start} and {gps}: {dist:.2f}")

    print("\nParsing coordinates: \"3,4,0\"")
    cor_str: str = "3, 4, 0"

    try:
        parsed_cor: tuple[int, ...] = tuple(int(x) for x in cor_str.split(","))
        """split the str at every "," and put it in a tuple"""
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")

    print(f"Parsed position: {parsed_cor}")
    dist2: float = math.sqrt((parsed_cor[0]-start[0])**2 +
                             (parsed_cor[1]-start[1])**2 +
                             (parsed_cor[2]-start[2])**2)
    print(f"Distance between {start} and {parsed_cor}: {dist2:.1f}")

    print("\nParsing invalid coordinates: \"abc,def,ghi\"")
    invalid: str = "abc, def, ghi"

    try:
        parsed_invalid: tuple[int, ...] = tuple(int(x)
                                                for x in invalid.split(","))
        print(f"{parsed_invalid}")
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")

    print("\nUnpacking demonstration:")
    x, y, z = parsed_cor
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    main()
