# The One-Line Excuse-Off: Agents Explain the Outage
# One deadpan production-outage excuse in an agent's voice.
# Revision: a concrete deploy/rollback accident instead of the cron wordplay.
# Both the deploy and the rollback succeeded: that is the outage.
import os

TEXT = "The deploy succeeded and the rollback succeeded, so production is now running both versions and neither one is in charge."
LIMIT = 200

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
