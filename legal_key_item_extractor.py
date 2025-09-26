import re
from collections import namedtuple

KeyItem = namedtuple('KeyItem', ['item', 'page', 'line'])

def extract_key_items_from_txt(doc_path, num_items=10):
    key_items = []
    with open(doc_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    lines_per_page = 40
    candidates = []
    for idx, line in enumerate(lines):
        if re.search(r'\b(argument|claim|contend|assert|oppose|support|challenge|defend|rebut|affirm)\b', line, re.I):
            page = idx // lines_per_page + 1
            line_num = idx % lines_per_page + 1
            candidates.append(KeyItem(line.strip(), page, line_num))
    key_items = candidates[:num_items]
    return key_items

def extract_key_items_from_pdf(doc_path, num_items=10):
    from PyPDF2 import PdfReader
    key_items = []
    reader = PdfReader(doc_path)
    candidates = []
    for page_num, page in enumerate(reader.pages, 1):
        text = page.extract_text()
        if not text:
            continue
        lines = text.split('\n')
        for line_num, line in enumerate(lines, 1):
            if re.search(r'\b(argument|claim|contend|assert|oppose|support|challenge|defend|rebut|affirm)\b', line, re.I):
                candidates.append(KeyItem(line.strip(), page_num, line_num))
    key_items = candidates[:num_items]
    return key_items

if __name__ == "__main__":
    # Use raw string for Windows path
    doc_path = r"C:\Users\Kshit\OneDrive\Desktop\testp\Amicus Brief on Behalf of Mississippi, Alabama, Alaska, Arkansas etc....pdf"
    # For PDF
    items = extract_key_items_from_pdf(doc_path)
    # For TXT, use: items = extract_key_items_from_txt(doc_path)
    print("Top Key Items:")
    for i, item in enumerate(items, 1):
        print(f"{i}. {item.item}\n   (Page {item.page}, Line {item.line})\n")