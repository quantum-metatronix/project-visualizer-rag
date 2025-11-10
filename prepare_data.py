import json

def prepare_data_for_web():
    """Parses the project data file and converts it to JSON."""
    projects = []
    current_project = None

    with open("defined_projects_with_recommendations.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            if line.startswith("Project:"):
                if current_project:
                    projects.append(current_project)
                current_project = {"name": line.split(":")[1].strip(), "topic": "", "conversations": [], "recommendations": ""}
            elif line.startswith("Topic:"):
                if current_project:
                    current_project["topic"] = line.split(":")[1].strip()
            elif line.startswith("Conversations:"):
                if current_project:
                    current_project["conversations"] = [c.strip() for c in line.split(":")[1].split(",")]
            elif line.startswith("Recommendations:"):
                if current_project:
                    current_project["recommendations"] = line.split(":")[1].strip()

    if current_project:
        projects.append(current_project)

    with open("projects_data.json", "w") as f:
        json.dump(projects, f, indent=2)

if __name__ == "__main__":
    prepare_data_for_web()


