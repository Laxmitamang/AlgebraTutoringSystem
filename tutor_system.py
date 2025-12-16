from owlready2 import *
import os


class AlgebraTutor:
    def __init__(self, ontology_path):
        print("🧠 Initializing Algebra Tutoring System...")
        self.onto = get_ontology(ontology_path).load()
        self.student_name = ""
        self.current_topic = None
        print("✅ System ready!")

    def welcome(self):
        print("\n" + "=" * 60)
        print("🎓 WELCOME TO INTELLIGENT ALGEBRA TUTOR!")
        print("=" * 60)
        self.student_name = input("What's your name? ")
        print(f"\nHello {self.student_name}! Let's master algebra together! 🚀")

    def show_topics(self):
        print("\n📚 AVAILABLE TOPICS:")
        topics = []
        for indiv in self.onto.individuals():
            if hasattr(indiv, 'topicName') and indiv.topicName:
                topics.append(indiv)
                print(f"  {len(topics)}. {indiv.topicName[0]}")
        return topics

    def start(self):
        self.welcome()
        topics = self.show_topics()

        if topics:
            choice = input("\nWhich topic would you like to start with? (1-4): ")
            try:
                topic_idx = int(choice) - 1
                if 0 <= topic_idx < len(topics):
                    self.current_topic = topics[topic_idx]
                    self.study_topic(self.current_topic)
                else:
                    print("❌ Please choose a valid number.")
            except ValueError:
                print("❌ Please enter a number.")

    def study_topic(self, topic):
        print(f"\n📖 Studying: {topic.topicName[0]}")
        print(f"📝 {topic.topicDescription[0]}")

        # Find problems for this topic
        problems = []
        for indiv in self.onto.individuals():
            if hasattr(indiv, 'questionText') and indiv.questionText:
                # Check if this problem belongs to current topic
                if hasattr(indiv, 'hasTopic') and topic in indiv.hasTopic:
                    problems.append(indiv)

        if problems:
            print(f"\n🧮 Found {len(problems)} practice problems:")
            for i, problem in enumerate(problems, 1):
                print(f"\nProblem {i}: {problem.questionText[0]}")
                answer = input("Your answer: ")
                if answer == problem.correctAnswer[0]:
                    print("✅ Correct! Excellent work!")
                else:
                    print(f"❌ Not quite. Hint: {problem.hasHint[0]}")
                    print(f"Common error: {problem.commonError[0] if hasattr(problem, 'commonError') else ''}")
        else:
            print("No practice problems found for this topic.")


# MAIN EXECUTION
if __name__ == "__main__":
    tutor = AlgebraTutor("ontology/TutoringSystem.rdf")
    tutor.start()