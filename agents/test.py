
import base64
import httpx
def define_the_pdf():
  # pdf_url ="https://acdisc.gsfc.nasa.gov/data/CMS/MICASA_FLUX_D.1/doc/MiCASA_README.pdf"
  pdf_url = "https://github.com/py-pdf/sample-files/blob/main/001-trivial/minimal-document.pdf"
  pdf_content = httpx.get(pdf_url).content
  pdf_data = base64.b64encode(pdf_content).decode("utf-8")
  print(pdf_data)
  return pdf_data

define_the_pdf()