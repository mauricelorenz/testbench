#!/usr/bin/env python3

class MyClass:
	def __len__(self):
		return -1


def main() -> None:
	my_class = MyClass()
	try:
		print(f"len(): {len(my_class)} ")
	except Exception as e:
		print(f"Error: {e}")
	try:
		print(f"__len__: {my_class.__len__()}")
	except Exception as e:
		print(f"Error: {e}")


if __name__ == "__main__":
	main()
