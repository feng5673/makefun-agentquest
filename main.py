"""One sentence to grow AgentQuest: turn daily check-ins into a streak badge."""
import os
# The idea itself is the entry: 168 characters, one sentence, no extra output.
RULE = "Turn daily check-ins into a streak badge that levels up and can only be minted once a day, so skipping a day visibly costs progress and friends start comparing streaks."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
if __name__ == "__main__":
    main()
