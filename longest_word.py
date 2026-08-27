sentence = input("Sentence: ")
longest = max(sentence.split(), key=len)
print("Longest word:", longest, f"({len(longest)} letters)")
