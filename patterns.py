# Q2. Nested-Loop Program
# Write a program that uses a loop inside another loop.
# Print the multiplication tables from 1 to 10 as a neat grid.


print("Multiplication Tables from 1 to 10")

# outer loop is for rows
for i in range(1, 11):
    # inner loop is for columns
    for j in range(1, 11):
        print(i * j, end="\t")
    # go to the next line after each row
    print()
