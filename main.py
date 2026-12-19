# make.fun bounty: u-geanvitor1-cat-s-out-of-office-aa7fccc5
import os
line = "Out of office: my human's on vacation and I'm asleep on their keyboard \u2014 emergencies: shake the treat bag; everything else gets sat on until Monday."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f: f.write(line)
