import os
from nodes.user_input_node import UserInputNode
from nodes.agent_node import AgentNode
from nodes.memory_node import MemoryNode
from nodes.judge_node import JudgeNode
from utils.logger import log

class DebateOrchestrator:
    def __init__(self):
        self.ui = UserInputNode()
        self.mem = MemoryNode()
        self.judge = JudgeNode()
        self.agents = {
            'Scientist': AgentNode("A", "Scientist"),
            'Philosopher': AgentNode("B", "Philosopher")
        }
        self.total_rounds = 8
        
    def _print_header(self, topic: str):
        print("\n" + "="*60)
        print(f"DEBATE: {topic}".center(60))
        print("="*60)
        print(f"Participants: {' vs. '.join(self.agents.keys())}")
        print(f"Rounds: {self.total_rounds} (4 per participant)")
        print("-"*60 + "\n")
    
    def _validate_arguments(self, message: str, history: list) -> bool:
        """Ensure no repeated arguments and maintain logical flow."""
        message = message.lower().strip()
        
        # Check for duplicate messages
        for entry in history:
            if message == entry['msg'].lower():
                log(f"[Validation] Duplicate argument detected: {message[:50]}...")
                return False
                
        # Additional validation logic can be added here
        return True

    def run_debate(self):
        # Get topic from user
        data = self.ui.run()
        topic = data["topic"]
        self._print_header(topic)
        
        last_message = ""
        history = []
        
        try:
            # Run debate rounds
            for r in range(1, self.total_rounds + 1):
                speaker = 'Scientist' if r % 2 == 1 else 'Philosopher'
                current_agent = self.agents[speaker]
                
                # Get memory and generate response
                memory = self.mem.get_memory()["summary"]
                message = current_agent.speak(topic, r, memory, last_message)
                
                # Validate the argument
                if not self._validate_arguments(message, history):
                    message += " (Note: Modified due to duplication)"
                
                # Update memory and history
                self.mem.update(speaker, message, r)
                last_message = message
                history.append({
                    'speaker': speaker,
                    'msg': message,
                    'round': r
                })
                
                # Print the debate progress
                print(f"[Round {r}] {speaker}: {message}\n")
            
            # Judge the debate
            print("\n" + "="*60)
            print("DEBATE CONCLUDED".center(60))
            print("="*60)
            
            verdict = self.judge.judge(topic, history)
            print(verdict)
            
            log("[Run finished] Debate complete.")
            
        except KeyboardInterrupt:
            print("\n\nDebate was interrupted by user.")
        except Exception as e:
            log(f"[ERROR] {str(e)}")
            print(f"\nAn error occurred: {str(e)}")
        finally:
            print("\nLogs saved to: logs/debate_log.txt")

def main():
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    # Run the debate
    debate = DebateOrchestrator()
    debate.run_debate()

if __name__ == "__main__":
    main()
