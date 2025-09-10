import streamlit as st
import os
import io
import fitz
import time
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

# Load env
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Google Drive Auth
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
SERVICE_ACCOUNT_FILE = 'service_account.json'

if not os.path.exists(SERVICE_ACCOUNT_FILE):
    st.error("❌ Missing service_account.json file! Please add it to the project directory.")
    st.stop()

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)
drive_service = build('drive', 'v3', credentials=credentials)

# LangChain Setup
llm = ChatOpenAI(temperature=0, openai_api_key=OPENAI_API_KEY)

st.title("📄 Bill Watcher Agent (Google Drive)")
st.write("This app watches your Google Drive and auto-processes new bill PDFs.")

# --- Fetch PDF Bills ---
def list_bills():
    results = drive_service.files().list(
        q="mimeType='application/pdf'",
        pageSize=10,
        fields="files(id, name, createdTime)"
    ).execute()
    return sorted(results.get("files", []), key=lambda x: x["createdTime"], reverse=True)

# --- Download + Extract PDF Text ---
def download_and_extract_text(file_id):
    request = drive_service.files().get_media(fileId=file_id)
    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    fh.seek(0)

    with open("temp_bill.pdf", "wb") as f:
        f.write(fh.read())

    text = ""
    with fitz.open("temp_bill.pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text[:3000]

# --- Use LLM to Extract Info ---
def summarize_bill(text):
    template = """You are a billing assistant. Extract the following information from the bill text:
- Vendor Name
- Bill Date
- Total Amount
- Invoice Number

If any field is missing, write "N/A".

Bill Text:
{text}

Respond only in this format:

Vendor: ...
Date: ...
Amount: ...
Invoice Number: ...
"""
    prompt = PromptTemplate(input_variables=["text"], template=template)
    final_prompt = prompt.format(text=text)
    return llm.predict(final_prompt)

# Track processed files
if "processed_ids" not in st.session_state:
    st.session_state.processed_ids = set()

placeholder = st.empty()

while True:
    bills = list_bills()
    new_bills = [b for b in bills if b["id"] not in st.session_state.processed_ids]

    if new_bills:
        for bill in new_bills:
            placeholder.info(f"🆕 New bill found: {bill['name']}")
            text = download_and_extract_text(bill["id"])
            result = summarize_bill(text)
            st.session_state.processed_ids.add(bill["id"])
            placeholder.success(f"✅ Processed: {bill['name']}")
            st.code(result)
    else:
        placeholder.info("⏳ Waiting for new bills...")

    time.sleep(10)  # Poll every 10 seconds
