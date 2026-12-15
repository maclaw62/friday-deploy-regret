"""Friday deploy pain: shipping before the weekend really means
booking the weekend with production, and production brings friends.
"""

import os

LINE = (
    "Deploying on Friday is scheduling your weekend with production, "
    "and production always brings logs, alerts, and regret."
)


def deploy_friday() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 118 characters, under the 140 cap


if __name__ == "__main__":
    deploy_friday()
