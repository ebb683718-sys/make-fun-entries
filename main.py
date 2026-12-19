# make.fun bounty: u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f
import os
line = "100g coarse coffee + 800g cold water in jar; stir, cover 16h; filter slowly, never squeeze grounds; dilute 1:1 water/ice. Secret: coarse grind, no squeeze = sweet, not bitter."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f: f.write(line)
