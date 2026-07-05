import wikipedia

topic = input("Enter topic: ")

result = wikipedia.summary(topic, sentences=3)

print(result)