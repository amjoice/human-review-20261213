import os

REVIEW = "Customer support is just other humans whispering 'same' — fixes nothing, somehow helps; three stars, minus two for group chats: ★★★☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
