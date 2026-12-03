emails = []
inside = False
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if line.startswith("Log:"):
            inside = True
            emails.append([])
            continue
        if line.startswith("This automatic notification"):
            inside = False
        if inside and line.strip() and not line.startswith("-----"):
            emails[-1].append(line)

with open("output.txt", "w", encoding="utf-8") as out:
    for i, log in enumerate(emails, 1):
        out.write(f"Email {i}: {len(log)} lines\n")
        print(f"Email {i}: {len(log)} lines")
        for l in log:
            out.write("   " + l + "\n")
            print("   " + l)
