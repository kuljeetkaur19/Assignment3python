def fact_rec(num):

    if num == 1 :
        return 1

    else:
        return (num * fact_rec(num - 1))
print("=========================")
numbers_fact=int(input("Enter a number:"))
print("=========================")

output_fact=fact_rec(numbers_fact)
print(f"Factorial of {numbers_fact} is: {output_fact}")
print("=========================")
