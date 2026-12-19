# O(n2). - n * n = n2 - less efficient from complexity standpoint
def print_items(n):
	
	for i in range(n):
		for j in range(n):
			print(i,j)
			
print_items(10)
 