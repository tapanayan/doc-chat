from dboperations import executeQuery
from embed import perform_embedding

def askQuestion():
    query=str(input("Enter your query here:"))
    vector = perform_embedding([query])
    executeQuery(query_text= query,query_vector= vector[0])
    continue_conversation=str(input("If you want to ask any more question, press Y otherwise press any other key:"))
    if continue_conversation == 'Y':
        askQuestion()
    else:
        print('End of session')

askQuestion()