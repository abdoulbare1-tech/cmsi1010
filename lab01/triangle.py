def print_triangle(character, lines):
    for count in range(1, lines + 1):
        print(character * count)


def print_upside_down_triangle(character, lines):
    for count in range(lines, 0, -1):
        print(character * count)


print_triangle(character="@", lines=2)
print_triangle(character="&", lines=13)
print_triangle(character="o", lines=5)


def print_triangle(character, lines):
    for count in range(1, lines + 1):
        print(character * count)


for size in range(1, 21):
    print_triangle(character="@", lines=size)

print_upside_down_triangle(character="@", lines=5)
print_upside_down_triangle(character="@", lines=10)
print_upside_down_triangle(character="&", lines=16)
