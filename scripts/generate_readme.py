
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

README = Path("README.md")
SOLUTIONS = Path("solutions")

START = "<!-- START_TABLE -->"
END = "<!-- END_TABLE -->"


def get_metadata(slug):
    query = """
    query getQuestionDetail($titleSlug: String!) {
        question(titleSlug: $titleSlug) {
            questionFrontendId
            title
            difficulty
            topicTags {
                name
            }
        }
    }
    """

    payload = {
        "query": query,
        "variables": {"titleSlug": slug}
    }

    request = Request(
        "https://leetcode.com/graphql",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Referer": "https://leetcode.com/",
            "User-Agent": "Mozilla/5.0"
        }
    )

    try:
        with urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

        question = data.get("data", {}).get("question")

        if not question:
            return None

        return {
            "title": question["title"],
            "difficulty": question["difficulty"],
            "topics": ", ".join(
                tag["name"]
                for tag in question.get("topicTags", [])
            )
        }

    except Exception as error:
        print(f"Metadata unavailable for {slug}: {error}")
        return None


def collect_problems():
    problems = {}

    if not SOLUTIONS.exists():
        print("Solutions folder not found.")
        return []

    for folder in SOLUTIONS.iterdir():

        if not folder.is_dir():
            continue

        match = re.match(r"^(\d+)-(.+)$", folder.name)

        if not match:
            continue

        number, slug = match.groups()

        java_files = sorted(folder.rglob("*.java"))

        if not java_files:
            print(f"No Java file found in {folder}")
            continue

        metadata = get_metadata(slug)

        if metadata:
            title = metadata["title"]
            difficulty = metadata["difficulty"]
            topics = metadata["topics"] or "-"
        else:
            title = slug.replace("-", " ").title()
            difficulty = "-"
            topics = "-"

        solution_path = java_files[0].as_posix()

        row = (
            f"| {number} | {title} | {difficulty} | "
            f"{topics} | [Java]({solution_path}) |"
        )

        problems[number] = row

    return [
        problems[number]
        for number in sorted(problems, key=int)
    ]


def update_readme():
    if not README.exists():
        raise FileNotFoundError("README.md not found.")

    readme = README.read_text(encoding="utf-8")

    if START not in readme or END not in readme:
        raise ValueError(
            "START_TABLE or END_TABLE markers are missing from README."
        )

    before, remaining = readme.split(START, 1)
    _, after = remaining.split(END, 1)

    rows = collect_problems()

    table = "\n".join(rows)

    new_readme = (
        before
        + START
        + "\n\n"
        + "| # | Problem | Difficulty | Topic | Solution |\n"
        + "|---|---------|------------|-------|----------|\n"
        + table
        + "\n\n"
        + END
        + after
    )

    if new_readme != readme:
        README.write_text(new_readme, encoding="utf-8")
        print("README Updated Successfully!")
    else:
        print("README is already up to date.")


if __name__ == "__main__":
    update_readme()
