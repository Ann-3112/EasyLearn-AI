from pipelines import pipeline

qa = pipeline("question-generation")
s = qa("Hi am likhil")

print(s)