import time # is used to measure the time taken by the user to type the words. It allows us to calculate the typing speed in words per minute (WPM) and also to determine how long it took for the user to complete the typing test.
import random  # is used to shuffle the words in the list. Shuffling words means to change the order of the words in the list randomly, so that each time you run the program, you get a different set of words to type.


sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "This is the way for us to reference the object of the class."
]
 
def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()  # this will split the user's input into individual words and store them in a list called user_words.
    test_words = test_sentence.split()  # this will split the test sentence into individual words and store them in a list called test_words.
    correct_words = sum(1 for u, t in zip(user_words, test_words) if u == t)  # this will compare each word typed by the user with the corresponding word in the test sentence and count how many words are correct. It uses a generator expression inside the sum function to iterate through both lists simultaneously using zip.
    total_words = len(test_words)  # this will count the total number of words in the test sentence by calculating the length of the test_words list.
    accuracy = (correct_words / total_words) * 100  # this will calculate the accuracy percentage by dividing the number of correct words by the total number of words and multiplying by 100.
    return accuracy

def typing_test():  
    test_sentence = random.choice(sentences)  # this will randomly select a sentence from the list of sentences to be used in the typing test.
    print("Type the following sentence:")   
    print(test_sentence)  # this will display the selected sentence to the user, so they know what they need to type.
    print("press enter when you are done.")
    start_time = time.time()  # this will record the current time when the user starts typing. It is used to calculate how long it takes for the user to complete the typing test.
    user_input = input("\n start typing\n") # this will wait for the user to type the sentence and
    end_time = time.time()  # this will record the current time when the user finishes typing. It is used to calculate the total time taken for the typing test.
    time_taken = end_time - start_time  # this will calculate the total time taken for  the typing test by subtracting the start time from the end time.
    words_typed = len(user_input.split())  # this will count the number of words typed by the user by splitting the input string into words and counting them.
    
    word_count = len(test_sentence.split(" "))  # this will count the number of words in the test sentence by splitting the sentence into words and counting them.
    print("\n Results:")
    print(f"Time taken: {time_taken} seconds")  # this will display the time taken for the typing test, formatted to two decimal places.
    print(f"Words typed: {words_typed}")
    print(f"Typing speed: {word_count / (time_taken / 60):.2f} WPM")  # this will calculate and display the typing speed in words per minute (WPM) by dividing the number of words in the test sentence by the time taken in minutes.
    accuracy = measure_accuracy(user_input, test_sentence)  # this will call the measure_accuracy function to calculate the accuracy of the user's typing by comparing their input with the original test sentence.
    print(f"Accuracy: {accuracy:.2f}%")
typing_test()
    

