import re
revs = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("Details:"):
            m = re.search(r"rev=(\d+)", line)
            if m:
                revs.add(int(m.group(1)))

result = sorted(revs)
with open("output.txt", "w", encoding="utf-8") as out:
    for r in result:
        out.write(str(r) + "\n")
        print(r)
