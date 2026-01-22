class SecurePlant:
	def __init__(self, name: str, height: int, age: int) -> None:
		self._name = name
		self._height = height
		self._age = age
	
	def set_height(self, height: int) -> None:
		if height <= 0:
			self._height = height
		else:
			print("Error")
	
	def get_height(self) -> int:
		return self._height


if __name__ == "__main__":
	print("=== Garden Security System ===")
	rose = SecurePlant("Rose", 10, 30)
	print(f"Plant created: {rose.get_height()}")