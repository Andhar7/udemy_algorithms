# SO this run n plus n times or two n times... n + n = 2n times  - O(2n)

def print_items(n):

    for i in range(n):
        print(f"Here is i: {i}")
        for j in range(n):
            print(f"Here is j: {j}")

print_items(10)

 