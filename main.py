#!/usr/bin/env python3
"""Write the one-line Friday-deploy entry to /output/entry.txt."""
import os

LINE = "Deploying to production Friday at 4:58; by 4:59 on-call Priya sent a calendar invite: 'Weekend Post-Mortem (Recurring).'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
