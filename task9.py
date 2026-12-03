import re
ips = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("Received:"):
            ips.update(re.findall(r"\[(\d+\.\d+\.\d+\.\d+)\]", line))

result = sorted(ips, key=lambda ip: tuple(map(int, ip.split("."))))
with open("output.txt", "w", encoding="utf-8") as out:
    for ip in result:
        out.write(ip + "\n")
        print(ip)
