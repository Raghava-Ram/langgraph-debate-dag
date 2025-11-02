from typing import List, Dict, Optional
from utils.logger import log
import random

class AgentNode:
    def __init__(self, name: str, persona: str):
        self.name = name
        self.persona = persona
        self.used_arguments: List[str] = []
        
        # Expanded knowledge base for more dynamic debates
        self.knowledge_base: Dict[str, List[str]] = {
            "Scientist": [
                "AI systems have measurable risks and require standardized testing before deployment.",
                "Data-driven evaluation and oversight reduce harm in high-risk domains.",
                "Clear safety protocols are essential for public trust.",
                "A harm-minimization approach ensures safe innovation.",
                "Controlled experimentation with AI systems is necessary to prevent unintended consequences.",
                "Standardized benchmarks help compare AI system safety and effectiveness.",
                "Peer review processes ensure AI systems meet established safety criteria.",
                "Risk assessment frameworks are crucial for AI deployment in sensitive areas."
            ],
            "Philosopher": [
                "Regulation can constrain exploration essential for progress.",
                "Strict rules may stifle autonomy and creativity in AI development.",
                "Ethical thinking evolves through open dialogue, not control.",
                "Overregulation often delays social and intellectual growth.",
                "The nature of intelligence itself suggests that rigid constraints may limit potential breakthroughs.",
                "Historical precedents show that innovation often thrives in less regulated environments.",
                "The ethical implications of AI should be examined through multiple philosophical lenses.",
                "The concept of artificial consciousness challenges traditional regulatory frameworks."
            ]
        }

    def _get_unique_argument(self, topic: str, round_no: int) -> str:
        """Select a unique argument that hasn't been used yet."""
        available_args = [arg for arg in self.knowledge_base[self.persona] 
                        if arg not in self.used_arguments]
        
        if not available_args:
            # If we've used all arguments, start reusing but with variations
            self.used_arguments = []
            available_args = self.knowledge_base[self.persona]
            
        # Select and track the argument
        selected = random.choice(available_args)
        self.used_arguments.append(selected)
        return selected

    def _generate_response(self, message: str, round_no: int) -> str:
        """Generate a response to the opponent's message with better context handling."""
        message_lower = message.lower()
        
        # Define response templates based on detected themes
        response_templates = {
            'risk': [
                "While safety is important, we must consider {argument}",
                "That perspective on safety overlooks {argument}",
                "A more nuanced view would consider {argument}",
                "That argument about risk fails to account for {argument}",
                "Let's not forget that {argument}",
                "An alternative perspective shows that {argument}"
            ],
            'freedom': [
                "While autonomy is valuable, we must consider {argument}",
                "Freedom must be balanced with {argument}",
                "That view on autonomy doesn't address {argument}",
                "True progress requires balancing freedom with {argument}",
                "The concept of freedom is complex when we consider {argument}",
                "Autonomy becomes more meaningful when we include {argument}"
            ],
            'regulation': [
                "Regulation should be designed to ensure {argument}",
                "The purpose of regulation is to facilitate {argument}",
                "Effective regulation must account for {argument}",
                "The challenge with regulation is balancing {argument}",
                "We need smart regulation that enables {argument}",
                "The impact of regulation extends to {argument}"
            ],
            'default': [
                "Building on that point, {argument}",
                "This relates to the broader issue of {argument}",
                "An important consideration is {argument}",
                "We should also think about {argument}",
                "This connects to the idea that {argument}",
                "From a different perspective, {argument}"
            ]
        }
        
        # Determine the most relevant theme
        theme = 'default'
        if any(word in message_lower for word in ['risk', 'safety', 'danger']):
            theme = 'risk'
        elif any(word in message_lower for word in ['freedom', 'autonomy', 'liberty']):
            theme = 'freedom'
        elif any(word in message_lower for word in ['regulation', 'law', 'rule', 'policy']):
            theme = 'regulation'
        
        # Get a unique argument and format it naturally
        argument = self._get_unique_argument("", round_no)
        
        # Ensure the argument starts with lowercase for proper sentence structure
        if argument and argument[0].isupper():
            argument = argument[0].lower() + argument[1:]
        
        # Select and format the response
        template = random.choice(response_templates[theme])
        response = template.format(argument=argument)
        
        # Ensure the response is properly capitalized
        if response and response[0].islower():
            response = response[0].upper() + response[1:]
            
        return response

    def speak(self, topic: str, round_no: int, memory_summary: str, last_message: str) -> str:
        """Generate a response for the current turn with improved context awareness."""
        try:
            # If it's an even round, respond to the last message
            if last_message and round_no % 2 == 0:
                # Generate a response to the last message
                response = self._generate_response(last_message, round_no)
                
                # Get a short context (first 30-50 chars) for the response
                context = last_message[:random.randint(30, 50)]
                if len(last_message) > 50:
                    # Find the last space to avoid cutting words
                    last_space = context.rfind(' ')
                    if last_space > 20:  # Ensure we have enough context
                        context = context[:last_space] + '...'
                    else:
                        context = context + '...'
                
                # Format the response to reference the context naturally
                response = f"In response to '{context}', {response.lower() if response else ''}"
            else:
                # Start a new line of argument
                response = self._get_unique_argument(topic, round_no)
                
                # Occasionally reference the topic for better coherence
                if random.random() < 0.3:  # 30% chance to reference the topic
                    topic_refs = [
                        f"On the topic of {topic.lower()}, ",
                        f"When considering {topic.lower()}, ",
                        f"In the context of {topic.lower()}, "
                    ]
                    response = random.choice(topic_refs) + response[0].lower() + response[1:]

            # Clean up any double spaces or punctuation issues
            response = ' '.join(response.split())
            response = response.replace(' ,', ',').replace(' .', '.').replace(' ?', '?')
            
            # Ensure proper capitalization
            if response and response[0].islower():
                response = response[0].upper() + response[1:]
                
            log(f"[Agent:{self.name}] Round {round_no}: {response[:100]}...")
            return response
            
        except Exception as e:
            log(f"[Agent:{self.name} Error] {str(e)}")
            # Fallback response if something goes wrong
            return self._get_unique_argument(topic, round_no) or "I'd like to make a point about this topic."
