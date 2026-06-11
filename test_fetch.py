import requests
from readability import Document
from bs4 import BeautifulSoup
import sys
import io

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

url = "https://mp.weixin.qq.com/s/v8zahY8gT3dJAz0yokkTgQ"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

resp = requests.get(url, headers=headers, timeout=15)
print(f"Status: {resp.status_code}, Length: {len(resp.text)}")

doc = Document(resp.text)
title = doc.title()
summary = doc.summary()

print(f"Title: {title}")
print(f"Summary HTML length: {len(summary)}")
print("="*60)

# Extract text from summary
soup = BeautifulSoup(summary, "lxml")
# Remove script, style, nav elements
for tag in soup.find_all(['script', 'style', 'nav', 'footer', 'iframe']):
    tag.decompose()

# Get all text
text = soup.get_text(separator='\n')
# Clean up excessive newlines
lines = [line.strip() for line in text.split('\n') if line.strip()]
cleaned = '\n\n'.join(lines)

# Save to file to avoid encoding issues
output_path = r"C:\Users\22980\Desktop\curcor\article_content.txt"
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(cleaned)

print(f"Saved to {output_path}")
print(f"Content length: {len(cleaned)} chars")
print("\n--- First 2000 chars ---")
print(cleaned[:2000])
