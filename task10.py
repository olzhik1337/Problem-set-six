emails = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("From "):
            emails.append([])
        if emails and "gradebook" in line.lower():
            emails[-1].append(line)

with open("output.txt", "w", encoding="utf-8") as out:
    for i, found in enumerate(emails, 1):
        out.write(f"Email {i}: {len(found)} lines\n")
        print(f"Email {i}: {len(found)} lines")
        for l in found:
            out.write("   " + l + "\n")
            print("   " + l)
