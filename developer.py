'''
In this File we are going to load the data from each department
and by following the RAG pipeline we are going to save the data in
vector DB individually
'''

import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


from langchain_community.vectorstores import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings


load_dotenv()


# Ollama Embedding Model
ollama_embedding = OllamaEmbeddings(
    model="nomic-embed-text-v2-moe:latest"
)


ollama_llm = ChatOllama(
    model="llama3.1"
)

for i in os.listdir("./data"):

    d = TextLoader(
        "./data/" + i,
        encoding="utf-8"
    )

    print(f"Data Collected Successfully from : {i} : file")


    documents = d.load()

    if len(documents[0].page_content.strip()) == 0:
        print(f"Skipping empty file : {i}")
        continue


    chunk_obj = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=100
    )


    result = chunk_obj.split_documents(documents)


    print(
        f"Number of Chunks in : {i} : File was : {len(result)}"
    )


    chroma_db = Chroma.from_documents(
        documents=result,
        embedding=ollama_embedding,
        persist_directory="./db/" + i + " database"
    )


    print(f"DB created Successfully for : {i}")
print("ALL DB created Successfully")
