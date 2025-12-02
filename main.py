import ollama

client = ollama.Client()

#mymodel = "deepseek-r1:8b"
mymodel = "gemma3"
myprompt = "What is MlOps?"

result = client.generate(model=mymodel, prompt=myprompt)

print(result.response)
