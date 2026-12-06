
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

README = Path("README.md")
SOLUTIONS = Path("solutions")

START = "<!-- START_TABLE -->"
END = "<!-- END_TABLE -->"


def get_metadata(slug):
    """Fetch problem difficulty and topics from LeetCode."""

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
        with urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        question = data.get("data", {}).get("question")

        if not question:
            return None

        return {
            "title": question["title"],
            "difficulty": question["difficulty"],
            "topics": ", ".join(
                tag["name"] for tag in question.get("topicTags", [])
            )
        }

    except Exception as error:
        print(f"Metadata unavailable for {slug}: {error}")
        return None


def collect_problems():
    problems = {}

    folders = []

    # New LeetHub folders at repository root
    for folder in Path(".").iterdir():
        if folder.is_dir() and re.match(r"^\d+-", folder.name):
            folders.append(folder)

    # Older solution folders
    if SOLUTIONS.exists():
        for folder in SOLUTIONS.iterdir():
            if folder.is_dir() and re.match(r"^\d+-", folder.name):
                folders.append(folder)

    for folder in folders:
        match = re.match(r"^(\d+)-(.+)$", folder.name)

        if not match:
            continue

        number, slug = match.groups()

        java_files = sorted(folder.rglob("*.java"))

        if not java_files:
            continue

        # Prefer root LeetHub folder if duplicate problem exists
        if number in problems:
            continue

        metadata = get_metadata(slug)

        title = (
            metadata["title"]
            if metadata else slug.replace("-", " ").title()
        )

        difficulty = metadata["difficulty"] if metadata else "-"
        topics = metadata["topics"] if metadata else "-"

        solution_path = java_files[0].as_posix()

        problems[number] = (
            f"| {number} | {title} | {difficulty} | "
            f"{topics} | [Java]({solution_path}) |"
        )

    return [
        problems[number]
        for number in sorted(problems, key=int)
    ]


def update_readme():
    readme = README.read_text(encoding="utf-8")

    if START not in readme or END not in readme:
        raise ValueError("README table markers are missing.")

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

    README.write_text(new_readme, encoding="utf-8")

    print("README Updated Successfully!")


if __name__ == "__main__":
    update_readme()
