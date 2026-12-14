"""Set explicit publication metadata on the compiled PDF without changing page content."""
from pathlib import Path
import sys
from pypdf import PdfReader, PdfWriter

path = Path(sys.argv[1] if len(sys.argv) > 1 else "paper/paper_review.pdf")
tmp = path.with_suffix(".metadata.tmp.pdf")
reader = PdfReader(str(path))
writer = PdfWriter()
writer.clone_document_from_reader(reader)
metadata = dict(reader.metadata or {})
metadata.update({
    "/Author": "Taechasith Kangkhuntod; Sittichai Ju-ey; Manisara Barameechai",
    "/Title": "What If Korat Had an AI Mayor? Auditing Evidence-Grounded Municipal Resource Allocation by a General-Purpose AI Agent",
})
writer.add_metadata(metadata)
with tmp.open("wb") as fh:
    writer.write(fh)
tmp.replace(path)
print(path)
