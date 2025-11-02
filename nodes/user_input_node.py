from utils.logger import log

class UserInputNode:
    def run(self):
        topic = input("Enter topic for debate: ").strip()
        if not topic:
            topic = "Should AI be regulated like medicine?"
            print("No topic entered, using default:", topic)
        log(f"[UserInput] topic={topic}")
        return {"topic": topic}
