
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'quiz.html')

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# We need to detect the "mojibake" or just replace the string if it was saved that way.
new_content = content.replace("â†", "&larr;").replace("â†’", "&rarr;")
# For the heart: "â ¤ï¸ "
new_content = new_content.replace("â ¤ï¸", "❤️")

if new_content != content:
    print("Replaced content.")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
else:
    print("No replacement made. Trying fallback patterns.")
    # Fallback: maybe the space is different or "ï¸" is special
    new_content = content.replace("Field Testing</a>", "&larr; Field Testing</a>")
    new_content = new_content.replace(">Back to Home", ">Back to Home &rarr;")
    new_content = new_content.replace("Made with", "Made with ❤️")
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
