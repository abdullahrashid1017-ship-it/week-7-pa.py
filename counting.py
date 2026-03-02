prompt = "\nTell me something, and I will repeat back to you:"
prompt += "\nEnter 'quit' to end the program."

message = ""
while message != 'quit':
    message = input(prompt)
    if message != 'quit':
     print(message) 
    # if the user types in 'quit' we repeat that back to the user.
    # I don't  want the program to do that, so what would I need to do for the program to stop doing that?

