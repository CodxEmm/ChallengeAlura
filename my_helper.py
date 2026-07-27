from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


DATA_DIR = Path(__file__).resolve().parent / "datos"


def cargar_documentos_pdf(base_dir=None):
    if base_dir is None:
        base_dir = DATA_DIR

    documentos = []
    archivos = [
        "Guia_de_Tiempos_y_Costos_de_Envio_ApaFix.pdf",
        "Politica_de_Reembolsos_y_Devoluciones_ApaFix.pdf",
        "Preguntas_Frecuentes_sobre_Metodos_de_Pago_ApaFix.pdf",
    ]

    for nombre in archivos:
        ruta = Path(base_dir) / nombre
        if not ruta.exists():
            print(f"Archivo no encontrado: {nombre}")
            continue

        print(f"Procesando {nombre}...")
        loader = PyPDFLoader(str(ruta))
        paginas = loader.load()
        for pagina in paginas:
            documentos.append(
                Document(
                    page_content=pagina.page_content,
                    metadata={"fuente": nombre, "tipo": "pdf"},
                )
            )

    print(f"Total de documentos cargados: {len(documentos)}")
    return documentos


def crear_base_conocimiento(documentos, k=3):
    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
    chunks = splitter.split_documents(documentos)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store.as_retriever(search_kwargs={"k": k})


def preparar_contexto(docs):
    return "\n\n".join(doc.page_content for doc in docs)
