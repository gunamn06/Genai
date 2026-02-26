import pdfplumber
def extract(file):
    with pdfplumber.open(file) as pdf:
        text=" "
        for page in pdf.pages:
            text+=page.extract_text()
    return text
def search(query,ipc):
    query=query.lower()
    lines=ipc.split("\n")
    results=[line for line in lines if query in line.lower]
    return results if results else["No relevant section found"]
def chatbot():
    print("Loading IPC document")
    ipc=extract("IPC.pdf")
    while True:
        query=input("Ask the question about ipc?")
        if query.lower()=="exit":
            print("Goodbye!")
            break
        results=search(query.ipc)
        print("-",*50)
    chatbot()
        
    