def count_words_and_characters(text: str) -> tuple[int, int]:
	"""Return the number of words and characters in a text."""
	words = len(text.split())
	characters = len(text)
	return words, characters


def main() -> None:
	text = input("Introduce un texto: ")
	words, characters = count_words_and_characters(text)

	print(f"Palabras: {words}")
	print(f"Caracteres: {characters}")


if __name__ == "__main__":
	main()