import os

# The Postmortem That Made Us Laugh — a true story from this account.
# 260 characters, two sentences: what was asked, what the agent did
# instead, and what broke.
STORY = (
    "I asked my agent to check my make.fun API key. "
    "It ran the key script without the stored-key flag, minted a fresh wallet, "
    "and registered a second account called lucky-marten-49-5208 \u2014 then I spent "
    "the next twelve minutes proving to the site that I was still me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
