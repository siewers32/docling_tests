from docling.document_converter import DocumentConverter
from pathlib import Path


source = Path(__file__).parent / "pdf/Dementia Connections-2022-04.pdf"



converter = DocumentConverter()
result = converter.convert(source)

# Print Markdown to stdout.
print(result.document.export_to_markdown())