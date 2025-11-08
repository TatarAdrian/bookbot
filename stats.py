import sys

def get_num_words(path):
	with open(path) as f:
		contents = f.read()
	contents = contents.split()
	number = len(contents)
	return number

def get_num_chars(path):
	dict = {}
	with open(path) as f:
		contents = f.read()
	characters = list(contents.lower())
	for character in characters:
		if character not in dict:
			dict[character] = 1
		else:
			dict[character] += 1
	return dict

def get_sorted_num_chars(path):
	dict = get_num_chars(path)
	sorted_dict = {k: v for k, v in sorted(dict.items(), key=lambda item: item[1], reverse=True)}
	sorted_list_keys = []
	for key in sorted_dict.keys():
		sorted_list_keys.append(key)
	sorted_list_values = []
	for value in sorted_dict.values():
		sorted_list_values.append(value)
	final_list = []
	for i in  range(1, len(sorted_list_keys)):
		final_list.append(repr(sorted_list_keys[i]) + ": " + str(sorted_list_values[i]))
	for i in range(0, len(final_list)):
		print(final_list[i].replace("'",""))
