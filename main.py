# pip install langchain faiss-cpu sentence-transformers python-dotenv
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

base_folder = "data"

#Read PDF document
loader = PyPDFDirectoryLoader(base_folder, glob="*.pdf")
docs = loader.load()

#Generate embeddings without API
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

#Divide docs in chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
split_docs = text_splitter.split_documents(docs)

#Create a vector database with FAISS
db = FAISS.from_documents(split_docs, embeddings)

#Ask a question 
query = input("Input your question: ") #e.g. O que a raposa disse ao pequeno princípe sobre sua rosa? (What the fox told little prince about his rose?)
results = db.similarity_search(query, k=2)

#Result
for i, res in enumerate(results, 1):
    print(f"\nResult {i}: {res.page_content}")
