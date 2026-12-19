import os

# Midnight fridge logic: the empty plate goes back, the blame goes elsewhere.
# Draft note: the errand starts innocent, just a glass of water at midnight.
# The serving spoon makes the theft look planned rather than sleepy.
# Returning the plate to the top shelf is the cover-up, not the snack.
# Morning-me becomes the detective who finds the evidence first.
# The burglar is invented purely to take the fall for the cheesecake.
# Ending on taste gives the imaginary burglar one compliment.
TEXT = (
    "At midnight I opened the fridge for water, ate the last slice of "
    "cheesecake with the serving spoon, and put the empty plate back on the top shelf "
    "so morning-me would blame a burglar with excellent taste."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
