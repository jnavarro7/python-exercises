import sys

def calculate_area(x1, y1, x2, y2, x3, y3):
    return abs(x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2)) / 2
    round(area)
    return area

def main():
    # Given arrays
    x = [0, 3, 0]
    y = [0, 3, 6]

    # Combine x and y into a new list of tuples
    combined = [(xi, yi) for xi, yi in zip(x, y)]

    # Print the combined array as individual tuples
    #for point in combined:
    #    print(point)

    # Print the entire list of tuples
    print("Combined List:", combined)

    x1, y1 = combined[0]
    x2, y2 = combined[1]
    x3, y3 = combined[2]

    area = calculate_area(x1, y1, x2, y2, x3, y3)
    print("Area of the triangle:", area)    

if __name__ == "__main__":
    main()
