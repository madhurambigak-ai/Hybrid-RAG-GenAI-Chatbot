
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from datetime import datetime

# 1. TNAU source URL
URL = "https://agritech.tnau.ac.in/expert_system/paddy/Schemes.html"

# 2. Send request to website
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    URL,
    headers=headers,
    timeout=30
)

response.raise_for_status()

print("Website connected successfully!")

# 3. Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# 4. Extract webpage text
content = soup.get_text(
    separator="\n",
    strip=True
)

# 5. Locate Tamil Nadu section
state_start = content.find("Tamil Nadu", content.find("State Level Schemes"))

kerala_start = content.find("Kerala", state_start)

# 6. Locate Central Schemes section
central_start = content.rfind("Central Schemes")

copyright_start = content.find("Copyright", central_start)

# 7. Validate section locations
if state_start == -1 or kerala_start == -1:
    raise ValueError(
        "Tamil Nadu section could not be identified."
    )

if central_start == -1:
    raise ValueError(
        "Central Schemes section could not be identified."
    )

if copyright_start == -1:
    copyright_start = len(content)

# 8. Extract required sections
tamil_nadu_content = content[state_start:kerala_start]

central_content = content[central_start:copyright_start]

# 9. Prepare Markdown content
markdown_content = f"""
# Tamil Nadu Paddy Agricultural Schemes

## Source Information

- Source: Tamil Nadu Agricultural University (TNAU)
- Website: {URL}
- Scraped Date: {datetime.now().strftime("%d-%m-%Y")}
- Crop: Paddy

---

# Part 1: Tamil Nadu State Level Schemes

{tamil_nadu_content}

---

# Part 2: Central Agricultural Schemes

{central_content}

---

## Important Note

This document contains information extracted from
the TNAU Agritech Portal.

Scheme details, subsidy amounts, eligibility conditions
and contact information should be verified with the
relevant government department before applying.

"""

# 10. Save Markdown file
output_folder = Path("data")

output_folder.mkdir(
    parents=True,
    exist_ok=True
)

output_file = output_folder / "tn_agri_schemes.md"

output_file.write_text(
    markdown_content,
    encoding="utf-8"
)

# 11. Display result
print("\nScraping completed successfully!")
print("Markdown file:", output_file)
print("Tamil Nadu content length:", len(tamil_nadu_content))
print("Central schemes content length:", len(central_content))
print("Total characters:", len(markdown_content))
