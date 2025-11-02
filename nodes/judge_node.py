from typing import Dict, List, Tuple
from utils.logger import log

class JudgeNode:
    def __init__(self, topic: str = ""):
        self.topic = topic.lower()
        self._set_weights_based_on_topic()
        
    def _set_weights_based_on_topic(self):
        """Dynamically adjust weights based on the topic's nature."""
        # Default weights (balanced approach)
        weights = {
            'relevance': 2,
            'evidence': 3,
            'originality': 2,
            'clarity': 3,
            'consistency': 2
        }
        
        # List of keywords that indicate philosophical/ethical topics
        philosophical_keywords = [
            'ethics', 'moral', 'should', 'ought', 'rights', 'justice',
            'fairness', 'values', 'principles', 'humanity', 'autonomy',
            'dignity', 'responsibility', 'freedom', 'equality'
        ]
        
        # List of keywords that indicate scientific/technical topics
        scientific_keywords = [
            'data', 'study', 'research', 'experiment', 'statistic',
            'analysis', 'measure', 'quantify', 'result', 'finding',
            'trial', 'test', 'model', 'algorithm', 'framework'
        ]
        
        # Count keyword matches
        phil_score = sum(1 for word in philosophical_keywords if word in self.topic)
        sci_score = sum(1 for word in scientific_keywords if word in self.topic)
        
        # Adjust weights based on topic
        if phil_score > sci_score:
            # Philosophical/ethical topic
            weights.update({
                'originality': 3,    # Higher weight for novel perspectives
                'evidence': 2,       # Slightly lower weight for evidence
                'relevance': 3,      # High relevance to ethical considerations
                'clarity': 2         # Slightly lower weight for structure
            })
        elif sci_score > phil_score:
            # Scientific/technical topic
            weights.update({
                'evidence': 4,       # Higher weight for data and facts
                'clarity': 4,        # High weight for clear communication
                'originality': 1,    # Lower weight for novelty
                'consistency': 3     # High weight for logical flow
            })
            
        self.evaluation_criteria = weights
        
    def _evaluate_argument(self, message: str, speaker: str, round_num: int) -> Dict[str, int]:
        """Evaluate a single argument based on predefined criteria."""
        # Update weights based on the current message's content
        self._set_weights_based_on_topic()
        score = {k: 0 for k in self.evaluation_criteria}
        
        # Convert message to lowercase for case-insensitive matching
        msg_lower = message.lower()
        
        # Log the current weights for transparency
        if round_num == 1 and speaker == 'Scientist':
            log(f"\n[DEBUG] Evaluation Weights: {self.evaluation_criteria}")
            # Recalculate scores for logging
            philosophical_keywords = [
                'ethics', 'moral', 'should', 'ought', 'rights', 'justice',
                'fairness', 'values', 'principles', 'humanity', 'autonomy',
                'dignity', 'responsibility', 'freedom', 'equality'
            ]
            scientific_keywords = [
                'data', 'study', 'research', 'experiment', 'statistic',
                'analysis', 'measure', 'quantify', 'result', 'finding',
                'trial', 'test', 'model', 'algorithm', 'framework'
            ]
            phil_score = sum(1 for word in philosophical_keywords if word in self.topic)
            sci_score = sum(1 for word in scientific_keywords if word in self.topic)
            log(f"[DEBUG] Topic Analysis - Scientific Terms: {sci_score}, Philosophical Terms: {phil_score}")
        
        # Enhanced keyword and pattern matching with scientific focus
        evaluation_patterns = {
            'relevance': [
                (['because', 'therefore', 'thus', 'since', 'as a result'], 1),
                (['relate', 'pertain', 'relevant', 'addresses', 'pertains to'], 2),
                (['topic', 'subject', 'issue', 'in the context of'], 1),
                (['as shown in', 'as demonstrated by', 'research confirms'], 2)  # Scientific relevance
            ],
            'evidence': [
                # Scientific evidence (higher points)
                (['data shows', 'research demonstrates', 'studies confirm', 'evidence suggests'], 4),
                (['statistically significant', 'p < 0.05', 'clinical trial', 'peer-reviewed'], 5),
                (['meta-analysis', 'systematic review', 'controlled study', 'empirical data'], 5),
                (['research indicates', 'study shows', 'data suggests', 'findings show'], 4),
                # Technical terms
                (['algorithm', 'model', 'framework', 'methodology', 'protocol'], 3),
                # General evidence
                (['example', 'case study', 'for instance', 'case in point'], 3),
                (['according to', 'as reported', 'studies show', 'research finds'], 2)
            ],
            'originality': [
                (['groundbreaking', 'revolutionary', 'paradigm shift'], 2),  # Higher impact terms
                (['new', 'innovative', 'novel', 'unique'], 1),
                (['perspective', 'approach', 'viewpoint', 'paradigm'], 1),
                (['unlike', 'contrary to', 'different from'], 0.5)  # Reduced points for common phrases
            ],
            'clarity': [
                # Structured arguments (higher points)
                (['in this study', 'our research shows', 'the data indicates'], 4),
                (['first', 'second', 'third', 'finally', 'in conclusion'], 3),
                (['to summarize', 'in summary', 'the key findings are'], 3),
                # Clear communication
                (['as shown in figure', 'as demonstrated by', 'the results show'], 3),
                (['clearly', 'specifically', 'precisely', 'concisely'], 2),
                (['in other words', 'that is', 'to clarify', 'to put it simply'], 2),
                # Scientific clarity
                (['based on the data', 'the evidence suggests', 'research supports'], 3),
                # Technical precision
                (['statistically significant', 'p < 0.05', 'confidence interval'], 3),
                (['according to the study', 'research indicates', 'data shows'], 2)
            ],
            'consistency': [
                (['furthermore', 'moreover', 'additionally', 'building upon'], 2),
                (['consistent with', 'in line with', 'similar to', 'corroborates'], 3),
                (['as previously mentioned', 'building on my earlier point', 'as established earlier'], 3),
                (['this aligns with', 'supporting this', 'reinforces the idea that'], 2)
            ]
        }
        
        # Score each criterion
        for criterion, patterns in evaluation_patterns.items():
            for keywords, points in patterns:
                if any(keyword in msg_lower for keyword in keywords):
                    score[criterion] += points
        
        # Bonus points for scientific and structured arguments
        word_count = len(message.split())
        
        # Bonus for detailed arguments
        if word_count > 15:
            score['relevance'] += 2
            score['evidence'] += 2
            
        # Bonus for scientific terminology
        science_terms = [
            'data-driven', 'empirical', 'statistical', 'analysis', 'research',
            'study', 'experiment', 'trial', 'results', 'findings', 'metrics',
            'quantitative', 'qualitative', 'peer-reviewed', 'validated', 'reproducible'
        ]
        
        # Bonus for structured arguments
        structure_indicators = [
            'first', 'second', 'third', 'finally', 'in conclusion',
            'study shows', 'research indicates', 'data suggests',
            'as demonstrated by', 'as shown in', 'according to research'
        ]
        
        # Apply bonuses
        science_bonus = sum(1 for term in science_terms if term in msg_lower)
        structure_bonus = sum(1 for term in structure_indicators if term in msg_lower)
        
        score['evidence'] += science_bonus * 2
        score['clarity'] += structure_bonus * 2
        
        # Ensure no negative scores and cap at reasonable maximum
        max_scores = {
            'relevance': 5,
            'evidence': 4,
            'originality': 3,
            'clarity': 4,
            'consistency': 4
        }
        score = {k: min(max(0, v), max_scores[k]) for k, v in score.items()}
        
        return score
    
    def judge(self, topic: str, history: List[dict]) -> str:
        """Evaluate the entire debate and declare a winner with detailed reasoning."""
        scores = {'Scientist': {k: 0 for k in self.evaluation_criteria},
                 'Philosopher': {k: 0 for k in self.evaluation_criteria}}
                 
        # Track argument quality metrics
        scientist_args = []
        philosopher_args = []
        
        # Analyze each argument
        for entry in history:
            speaker = entry['speaker']
            msg = entry['msg']
            
            # Get scores for this argument
            arg_scores = self._evaluate_argument(msg, speaker, entry['round'])
            
            # Apply weights and update scores
            for criterion, points in arg_scores.items():
                scores[speaker][criterion] += points * self.evaluation_criteria[criterion]
            
            # Track arguments for detailed analysis
            if speaker == 'Scientist':
                scientist_args.append((msg, arg_scores))
            else:
                philosopher_args.append((msg, arg_scores))
        
        # Evaluate each argument
        for entry in history:
            speaker = entry['speaker']
            if speaker in scores:
                arg_scores = self._evaluate_argument(entry['msg'], speaker, entry['round'])
                for criterion, points in arg_scores.items():
                    scores[speaker][criterion] += points * self.evaluation_criteria[criterion]
        
        # Calculate total scores with weights
        total_scores = {}
        for speaker in scores:
            total = 0
            for criterion, weight in self.evaluation_criteria.items():
                total += scores[speaker][criterion] * weight
            total_scores[speaker] = round(total, 2)
        
        # Generate detailed analysis
        analysis = [
            f"\n{' DEBATE ANALYSIS '.center(60, '=')}",
            f"Topic: {topic}",
            f"Total Rounds: {len(history)}",
            f"\n{' INDIVIDUAL SCORES '.center(60, '-')}"
        ]
        
        # Add detailed scores for each speaker
        for speaker in scores:
            analysis.append(f"\n{speaker.upper()}'S PERFORMANCE:")
            analysis.append("-" * 60)
            
            # Calculate percentages for each criterion
            max_possible = {k: 10 * self.evaluation_criteria[k] for k in scores[speaker]}
            percentages = {k: (scores[speaker][k] / max_possible[k] * 100) 
                         if max_possible[k] > 0 else 0 
                         for k in scores[speaker]}
            
            # Sort criteria by score (highest first)
            sorted_criteria = sorted(
                self.evaluation_criteria.items(),
                key=lambda x: scores[speaker][x[0]],
                reverse=True
            )
            
            # Add each criterion with a visual bar
            for criterion, weight in sorted_criteria:
                score = scores[speaker][criterion]
                pct = min(100, max(0, int(percentages[criterion])))
                bar = '█' * (pct // 5) + ' ' * (20 - (pct // 5))
                analysis.append(f"{criterion.title():<12} [{bar}] {score:>3.1f} ({pct}%)")
            
            analysis.append(f"\n{'Total Score:':<12} {total_scores[speaker]:.1f}")
        
        # Add argument highlights
        analysis.extend([
            f"\n{' ARGUMENT HIGHLIGHTS '.center(60, '-')}",
            "\nScientist's Strongest Argument:",
            f"- {max(scientist_args, key=lambda x: sum(x[1].values()))[0][:120]}..." if scientist_args else "No arguments",
            
            "\nPhilosopher's Strongest Argument:",
            f"- {max(philosopher_args, key=lambda x: sum(x[1].values()))[0][:120]}..." if philosopher_args else "No arguments"
        ])
        
        # Determine winner and generate detailed reasoning
        scientist_score = total_scores['Scientist']
        philosopher_score = total_scores['Philosopher']
        score_diff = abs(scientist_score - philosopher_score)
        
        if score_diff < 5:  # Close match
            winner = "It's a draw!"
            if scientist_score > philosopher_score:
                reason = ("Both debaters presented strong arguments, but the Scientist had a slight edge "
                         "in evidence and logical structure.")
            elif philosopher_score > scientist_score:
                reason = ("Both debaters were compelling, but the Philosopher presented more "
                         "nuanced perspectives and maintained better consistency.")
            else:
                reason = ("The debate was perfectly balanced, with both participants presenting "
                         "equally compelling and well-structured arguments.")
        else:
            if scientist_score > philosopher_score:
                winner = "Scientist"
                strengths = []
                if scores['Scientist']['evidence'] > scores['Philosopher']['evidence'] * 1.5:
                    strengths.append("stronger evidence")
                if scores['Scientist']['clarity'] > scores['Philosopher']['clarity'] * 1.2:
                    strengths.append("clearer arguments")
                if scores['Scientist']['relevance'] > scores['Philosopher']['relevance'] * 1.2:
                    strengths.append("better topic relevance")
                
                reason = (f"The Scientist won with {', '.join(strengths)}. "
                         f"Their arguments were more data-driven and systematically addressed the topic.")
            else:
                winner = "Philosopher"
                strengths = []
                if scores['Philosopher']['originality'] > scores['Scientist']['originality'] * 1.5:
                    strengths.append("more original perspectives")
                if scores['Philosopher']['consistency'] > scores['Scientist']['consistency'] * 1.2:
                    strengths.append("better argument flow")
                if len(philosopher_args) > len(scientist_args):
                    strengths.append("broader range of points")
                
                reason = (f"The Philosopher won with {', '.join(strengths)}. "
                         f"Their arguments provided deeper philosophical insights and broader context.")
        
        # Final verdict with visual separation and detailed scoring
        winner_message = (
            f"[WINNER] {winner.upper()} WINS! [TROPHY]" 
            if winner != 'draw' 
            else "[HANDSHAKE] IT'S A DRAW! [HANDSHAKE]"
        )
        
        # Calculate category scores
        def format_score(score, max_score=10, bar_length=20):
            filled = '█' * int(bar_length * score / max_score)
            empty = ' ' * (bar_length - len(filled))
            return f"[{filled}{empty}] {score:.1f}"
            
        # Add detailed scoring
        analysis.extend([
            f"\n{' FINAL VERDICT '.center(60, '=')}",
            f"\n{winner_message}",
            f"\n{'Scores:'.ljust(15)}{'Scientist':^15}{'Philosopher':^15}",
            '-' * 45
        ])
        
        # Add individual category scores
        for criterion in self.evaluation_criteria:
            s_score = scores['Scientist'][criterion]
            p_score = scores['Philosopher'][criterion]
            analysis.append(
                f"{criterion.capitalize() + ':':<15}"
                f"{format_score(s_score):<15}{format_score(p_score):<15}"
            )
            
        # Add total scores and reasoning
        analysis.extend([
            '-' * 45,
            f"{'Total:':<15}{scientist_score:>6.1f}{'':9}{philosopher_score:>6.1f}",
            f"\n\n{'REASONING:'.center(60, '-')}",
            f"\n{self._wrap_text(reason, 60)}",
            "\n" + "=" * 60
        ])
        
        verdict = "\n".join(analysis)
        log(verdict)
        return verdict
    
    def _wrap_text(self, text: str, width: int) -> str:
        """Wrap text to specified width while preserving words."""
        import textwrap
        return '\n'.join(['\n'.join(textwrap.wrap(line, width=width, 
                              break_long_words=False, replace_whitespace=False))
                          for line in text.splitlines() if line.strip()])
