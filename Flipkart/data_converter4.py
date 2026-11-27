# Flipkart\data_converter4.py
#----------------------------
# This code is responsible for taking a raw spreadsheet (CSV) and turning it into a
#  format that the AI can actually read and process.

import pandas as pd
# Document
from langchain_core.documents import Document

class DataConverter:
    def __init__(self, file_path:str):
        self.file_path = file_path

    # convert csv to multiple documents
    def convert(self) -> list[Document]:
        # read csv file
        df = pd.read_csv(self.file_path)
        # we want column only are product_title, review
        df = df[["product_title", "review"]]
        # convert dataframe to list of documents with product_title, review
        # looping each row and fetch only product_title, review
        # it means review is the content of the document and product_title is the metadata of the document
        docs= [
            Document(page_content=row["review"], metadata={"product_name": row["product_title"]}) 
            for index, row in df.iterrows() 
        ]
        return docs

    
    