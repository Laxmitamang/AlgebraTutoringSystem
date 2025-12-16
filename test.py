from owlready2 import *
import os

print("=" * 60)
print("🧠 TESTING ONTOLOGY LOAD")
print("=" * 60)

# Check if file exists
owl_path = "ontology/AlgebraTutoringSystem.owl"
print(f"📂 Looking for: {owl_path}")

if os.path.exists(owl_path):
    print("✅ OWL file found!")
    print(f"📏 File size: {os.path.getsize(owl_path)} bytes")

    try:
        # Load the ontology
        print("\n🔄 Loading ontology...")
        onto = get_ontology(owl_path).load()

        print("✅ Ontology loaded successfully!")

        # Count and display stats
        all_classes = list(onto.classes())
        all_individuals = list(onto.individuals())

        print("\n📊 ONTOLOGY STATISTICS:")
        print(f"   Classes: {len(all_classes)}")
        print(f"   Individuals: {len(all_individuals)}")

        # Show your main individuals
        print("\n📚 YOUR LEARNING TOPICS:")
        topic_count = 0
        for indiv in all_individuals:
            if hasattr(indiv, 'topicName') and indiv.topicName:
                print(f"   • {indiv.topicName[0]}")
                topic_count += 1

        print(f"\n🔢 Found {topic_count} learning topics")

        # Show practice problems
        print("\n📝 PRACTICE PROBLEMS:")
        problem_count = 0
        for indiv in all_individuals:
            if hasattr(indiv, 'questionText') and indiv.questionText:
                # Show first 50 chars of question
                question = indiv.questionText[0]
                if len(question) > 50:
                    question = question[:50] + "..."
                print(f"   • {question}")
                problem_count += 1

        print(f"\n🧮 Found {problem_count} practice problems")

    except Exception as e:
        print(f"❌ Error loading ontology: {e}")
        import traceback

        traceback.print_exc()

else:
    print("❌ OWL file not found!")
    print("Current directory:", os.getcwd())
    print("Files in ontology folder:", os.listdir("ontology"))

print("\n" + "=" * 60)