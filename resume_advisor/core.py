import base64
import io

import streamlit as st
from pdfminer3.converter import TextConverter
from pdfminer3.layout import LAParams
from pdfminer3.pdfinterp import PDFPageInterpreter, PDFResourceManager
from pdfminer3.pdfpage import PDFPage


def get_csv_download_link(dataframe, filename, label):
    csv = dataframe.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    return f'<a href="data:file/csv;base64,{b64}" download="{filename}">{label}</a>'


def extract_pdf_text(file_path):
    manager = PDFResourceManager()
    fake_file = io.StringIO()
    converter = TextConverter(manager, fake_file, laparams=LAParams())
    interpreter = PDFPageInterpreter(manager, converter)
    with open(file_path, 'rb') as fh:
        for page in PDFPage.get_pages(fh, caching=True, check_extractable=True):
            interpreter.process_page(page)
    text = fake_file.getvalue()
    converter.close()
    fake_file.close()
    return text


def render_pdf(file_path):
    with open(file_path, 'rb') as file:
        encoded_pdf = base64.b64encode(file.read()).decode('utf-8')
    iframe = f'<iframe src="data:application/pdf;base64,{encoded_pdf}" width="700" height="1000" type="application/pdf"></iframe>'
    st.markdown(iframe, unsafe_allow_html=True)
