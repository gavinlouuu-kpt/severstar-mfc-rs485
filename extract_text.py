import fitz
doc = fitz.open("docs/CS系列MFC通讯协议V2.3.pdf")
text = ""
for page in doc:
    text += page.get_text()
print(text)
