from fastapi import FastAPI, UploadFile, File
from haystack.nodes import FARMReader, EmbeddingRetriever, PreProcessor
from haystack.pipelines import ExtractiveQAPipeline
from haystack.document_stores import InMemoryDocumentStore
from haystack.utils import convert_files_to_docs
import os
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

# Expose Prometheus metrics
Instrumentator().instrument(app).expose(app)

# Initialize the document store with correct embedding dimension
document_store = InMemoryDocumentStore(embedding_dim=384)

# Load pre-trained models
reader = FARMReader(model_name_or_path="deepset/roberta-base-squad2", use_gpu=False)
retriever = EmbeddingRetriever(
    document_store=document_store,
    embedding_model="sentence-transformers/all-MiniLM-L6-v2",
)

# Add default educational content
docs = [
    {
        "content": "FastAPI is a modern web framework for building APIs with Python.",
        "meta": {"source": "doc1"},
    },
    {
        "content": "The mitochondrion is the powerhouse of the cell.",
        "meta": {"source": "biology"},
    },
    {
        "content": "Photosynthesis is the process by which green plants use sunlight to synthesize food from carbon dioxide and water.",
        "meta": {"source": "biology"},
    },
]

document_store.write_documents(docs)
document_store.update_embeddings(retriever)

# Create pipeline
pipeline = ExtractiveQAPipeline(reader=reader, retriever=retriever)

# Preprocessor
preprocessor = PreProcessor(
    split_length=100, split_overlap=10, split_respect_sentence_boundary=True
)


@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    os.makedirs("uploaded_docs", exist_ok=True)
    file_path = f"uploaded_docs/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Convert and preprocess
    raw_docs = convert_files_to_docs(dir_path="uploaded_docs")
    preprocessed_docs = preprocessor.process(raw_docs)
    document_store.write_documents(preprocessed_docs)
    document_store.update_embeddings(retriever)

    return {"message": f"{file.filename} uploaded and indexed."}


@app.get("/query/")
async def query(question: str, top_k: int = 5):
    prediction = pipeline.run(
        query=question,
        params={"Retriever": {"top_k": top_k}, "Reader": {"top_k": top_k}},
    )
    return {"answers": [a.answer for a in prediction["answers"]]}
