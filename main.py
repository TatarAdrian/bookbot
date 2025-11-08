from stats import get_num_words, get_num_chars, get_sorted_num_chars
import sys

def main():
	if len(sys.argv) < 2: 
  		print("Usage: python3 main.py <path_to_book>") 
  		sys.exit(1)
	print("============ BOOKBOT ============")
	print("Analyzing book found at ", sys.argv[1], " ...")
	print("----------- Word Count ----------")
	print("Found {} total words".format(get_num_words(sys.argv[1])))
	print("--------- Character Count -------")
	get_sorted_num_chars(sys.argv[1])
main()
