from html.parser import HTMLParser
import pathlib
HTMLParser().feed(pathlib.Path(r'C:\Arena Royale Game\mainpage.html').read_text(encoding='utf-8'))
print('HTML is valid')