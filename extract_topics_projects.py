
import pandas as pd

def extract_topics_and_projects(conversation_titles):
    topics = {}
    projects = {}

    keyword_to_topic = {
        "termux": "Termux/CXX Operations",
        "ssh": "Termux/CXX Operations",
        "copying files": "Termux/CXX Operations",
        "gcloud": "Cloud Infrastructure/GCP",
        "google cloud": "Cloud Infrastructure/GCP",
        "pulumi": "Infrastructure as Code (IaC)",
        "opentofu": "Infrastructure as Code (IaC)",
        "terraform": "Infrastructure as Code (IaC)",
        "spin": "WASM Microservices",
        "wasm": "WASM Microservices",
        "website builder": "Web Development",
        "website platform": "Web Development",
        "gui app": "Application Development",
        "python ide": "Application Development",
        "ai": "AI/Agentic Systems",
        "agentic": "AI/Agentic Systems",
        "copilot": "AI/Agentic Systems",
        "gemini": "AI/Agentic Systems",
        "horse racing": "Horse Racing Analytics",
        "tabgold": "Horse Racing Analytics",
        "betting": "Horse Racing Analytics",
        "database": "Data Management",
        "data integration": "Data Management",
        "credit score": "Financial Analysis",
        "mortgage": "Financial Analysis",
        "insurance": "Business Automation/Strategy",
        "business automation": "Business Automation/Strategy",
        "cybersecurity": "Cybersecurity",
        "gold weight fraud": "Fraud Detection/Ethics",
        "jeweler's": "Fraud Detection/Ethics",
        "manipulation": "Psychology/Ethics",
        "conditioning": "Psychology/Ethics",
        "gambling reform": "Social/Regulatory Issues",
        "south african gambling": "Social/Regulatory Issues",
        "free cloud service": "Cloud Services",
        "azure": "Cloud Services",
        "rothschild family": "Miscellaneous/General Knowledge",
        "israel's security": "Miscellaneous/General Knowledge",
        "coca plants": "Miscellaneous/General Knowledge",
        "walkie-talkie apps": "Mobile Applications",
        "voice playback": "Mobile Applications",
        "netstat": "Networking",
        "smart contract": "Blockchain/Web3",
        "hidden value in coins": "Finance/Collectibles",
        "spina zonke": "Gaming/Betting",
        "nolen musketeer": "Miscellaneous/General Knowledge",
        "rddi project": "Project Management",
        "diamond identification": "Gemology"
    }

    for title in conversation_titles:
        if pd.isna(title):
            continue
        title_lower = title.lower()
        found_topic = "Other"
        for keyword, topic_name in keyword_to_topic.items():
            if keyword in title_lower:
                found_topic = topic_name
                break
        
        if found_topic not in topics:
            topics[found_topic] = []
        topics[found_topic].append(title)

    for topic_name, convs in topics.items():
        project_name = topic_name.replace(" ", "_").replace("/", "_").lower() + "_project"
        projects[project_name] = {
            "topic": topic_name,
            "conversations": convs,
            "recommendations": []
        }

    return topics, projects

if __name__ == "__main__":
    with open("extracted_conversations.txt", "r") as f:
        conversation_titles = [line.strip() for line in f if line.strip()]

    topics, projects = extract_topics_and_projects(conversation_titles)

    with open("extracted_topics.txt", "w") as f:
        for topic, convs in topics.items():
            f.write(f"Topic: {topic}\n")
            for conv in convs:
                f.write(f"  - {conv}\n")
            f.write("\n")

    with open("defined_projects.txt", "w") as f:
        for project_name, project_data in projects.items():
            f.write(f"Project: {project_name}\n")
            f.write(f"  Topic: {project_data['topic']}\n")
            f.write(f"  Conversations: {', '.join(project_data['conversations'])}\n")
            f.write(f"  Recommendations: {', '.join(project_data['recommendations'])}\n")
            f.write("\n")

    print("Extracted topics and defined projects to extracted_topics.txt and defined_projects.txt")


