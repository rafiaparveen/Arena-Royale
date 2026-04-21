from html.parser import HTMLParser
import pathlib

path = pathlib.Path(r'C:\Arena Royale Game\first page.html')
text = path.read_text(encoding='utf-8')
HTMLParser().feed(text)
print('OK')
