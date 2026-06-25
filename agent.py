import os
import json
import subprocess
from groq import Groq
import sys
from dotenv import load_dotenv

load_dotenv()
print(os.environ.get("GROQ_API_KEY"))

# read the file and run pylint on it and return the analyse
def run_pylint (filepath):
    result = subprocess.run(
        ["pylint", filepath, "--output-format=text"],
        capture_output=True, text=True
    )
    return result.stdout

# read the file and return le contenur diyalha as a string 
def read_file(filepath):
    with open(filepath, "r") as f:
        return f.read()

def review_code(filepath):

 code = read_file(filepath)
 pylint_output = run_pylint(filepath)

 prompt = f"""
```

You are a senior software engineer doing a code review.

Here is the code to review:

```python
{code}
```

Here is the output from pylint:
{pylint_output}

Based on all of this, give me a structured code review.
For each issue found, use EXACTLY this format:

LINE: <line number>
SEVERITY: <Critical / High / Medium / Low>
ISSUE: <what is wrong>
WHY: <why it matters>
FIX: <what to do instead>

---

List every issue. Be specific and helpful like a senior developer would be.
"""

 client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

 response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

 return response.choices[0].message.content


def save_report(filepath, review):
    report_name = filepath.replace(".py", "_review.txt")
    with open(report_name, "w") as f:
        f.write("CODE REVIEW REPORT\n")
        f.write(f"File: {filepath}\n")
        f.write("=" * 50 + "\n\n")
        f.write(review)
    print(f"\n✅ Report saved to {report_name}")
   
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agent.py <your_file.py>")
    else:
        filepath = sys.argv[1]
        review = review_code(filepath)
        print("\n" + "=" * 50)
        print("CODE REVIEW REPORT")
        print("=" * 50)
        print(review)
        save_report(filepath, review)