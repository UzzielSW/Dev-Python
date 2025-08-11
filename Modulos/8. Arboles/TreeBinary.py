class Node:
	"""docstring for Node"""
	def __init__(self, data):
		super(Node, self).__init__()
		self.data = data
		self.left = None
		self.rigth = None


def print_tree(root, space=0, t=0):	
	COUNT = 3

	if root is None:
		return

	space+=COUNT

	print_tree(root.rigth, space, 1)

	for x in range(COUNT, space):
		print(" ",end="")

	if t == 1:
		print("/ ", root.data)
	elif t == 2:
		print("\\ ", root.data)
	else:
		print(root.data)

	print_tree(root.left, space, 2)


root = Node(1)
root.left = Node(2)
root.rigth = Node(3)
root.left.left = Node(4)
root.left.rigth = Node(5)
root.rigth.left = Node(6)
root.rigth.rigth = Node(7)
root.left.left.left = Node(8)
root.left.left.rigth = Node(9)
root.left.rigth.left = Node(10)
root.left.rigth.rigth = Node(11)
root.rigth.left.left = Node(12)
root.rigth.left.rigth = Node(13)
root.rigth.rigth.left = Node(14)
root.rigth.rigth.rigth = Node(15)
print("Binary tree:\n")
print_tree(root)
print()


		
