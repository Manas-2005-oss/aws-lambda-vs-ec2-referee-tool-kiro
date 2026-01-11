import os

def load_context():
    """Reads product.md as the source of truth."""
    if not os.path.exists("product.md"):
        return "Context file missing!"
    with open("product.md", "r") as f:
        return f.read()


def referee_answer(question, context):
    """Simple rule-based comparison engine."""

    question_lower = question.lower()

    # Cost comparison
    if "cost" in question_lower or "price" in question_lower:
        return """
💰 COST COMPARISON  
• Lambda → Cheaper for low traffic / pay-per-use  
• EC2 → Better for predictable workloads, but costly when idle
"""

    # Scalability
    if "scale" in question_lower or "scalability" in question_lower:
        return """
📈 SCALABILITY  
• Lambda → Auto-scales automatically  
• EC2 → Needs auto-scaling groups and configuration  
"""

    # Performance
    if "performance" in question_lower or "speed" in question_lower:
        return """
⚡ PERFORMANCE  
• Lambda → Cold starts may slow response  
• EC2 → Stable, consistent performance  
"""

    # Deployment
    if "deploy" in question_lower or "deployment" in question_lower:
        return """
🚀 DEPLOYMENT  
• Lambda → Deploys in seconds  
• EC2 → Requires instance setup and config  
"""

    # Use cases
    if "use case" in question_lower or "when to use" in question_lower:
        return """
🎯 USE CASES  
• Lambda → APIs, CRON, event-driven apps, background tasks  
• EC2 → ML workloads, gaming servers, streaming apps, databases  
"""

    # Default fallback → show context
    return "📘 Here is the full AWS Lambda vs EC2 context:\n\n" + context


def main():
    print("\n===============================")
    print(" 🔍 AWS Lambda vs EC2 Referee Tool")
    print("===============================\n")

    context = load_context()

    question = input("Ask your comparison question: ")

    print("\n📘 Referee’s Decision:\n")
    print(referee_answer(question, context))

    print("\n💡 Try asking:")
    print("  - Which is cheaper?")
    print("  - Which scales better?")
    print("  - Lambda vs EC2 for APIs?")
    print("  - Lambda vs EC2 for long-running apps?\n")


if __name__ == "__main__":
    main()
