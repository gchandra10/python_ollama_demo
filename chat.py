# from ollama import chat
# from ollama import ChatResponse

# response: ChatResponse = chat(model='gemma3', messages=[{
#     'role': 'user',
#     'content': 'Why is the sky blue?',
# },])
# print(response['message']['content'])
# # or access fields directly from the response object
# print(response.message.content)


from ollama import chat

stream = chat(
    model='gemma3',
    messages=[
        {'role': 'system', 'content': 'You are a knowledgeable assistant.'},
        {'role': 'user', 'content': 'Explain ML vs MLOps for a 10 year old.'},
    ],
    stream=True,
)

for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)