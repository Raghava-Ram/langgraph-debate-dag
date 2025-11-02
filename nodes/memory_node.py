from typing import List, Dict, Any
from utils.logger import log

class MemoryNode:
    def __init__(self, max_history: int = 10, summary_size: int = 4):
        """
        Initialize MemoryNode with configurable history and summary sizes.
        
        Args:
            max_history: Maximum number of historical entries to keep
            summary_size: Number of recent messages to include in the summary
        """
        self.history = []
        self.max_history = max_history
        self.summary_size = summary_size
        self.summary = ""
        self.speaker_statistics = {}
        
    def update(self, speaker: str, message: str, round_no: int) -> bool:
        """
        Update memory with a new message.
        
        Args:
            speaker: Name of the speaker
            message: The message content
            round_no: Current round number
            
        Returns:
            bool: True if update was successful, False if duplicate
        """
        # Check for duplicates
        if self._is_duplicate(message):
            log(f"[Memory] Duplicate message from {speaker} in round {round_no}")
            return False
            
        # Update history
        entry = {
            "speaker": speaker,
            "msg": message,
            "round": round_no,
            "timestamp": self._get_timestamp()
        }
        self.history.append(entry)
        
        # Update speaker statistics
        self._update_speaker_stats(speaker)
        
        # Update summary
        self._update_summary()
        
        # Trim history if needed
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
            
        log(f"[Memory] Updated - Round {round_no}: {speaker} spoke")
        return True
    
    def _is_duplicate(self, message: str) -> bool:
        """Check if message is a duplicate of the last message."""
        if not self.history:
            return False
        last_msg = self.history[-1]["msg"].strip().lower()
        return message.strip().lower() == last_msg
    
    def _update_speaker_stats(self, speaker: str) -> None:
        """Update statistics about each speaker's participation."""
        if speaker not in self.speaker_statistics:
            self.speaker_statistics[speaker] = 0
        self.speaker_statistics[speaker] += 1
    
    def _get_timestamp(self) -> str:
        """Get current timestamp in a readable format."""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _update_summary(self) -> None:
        """Update the summary with recent messages."""
        if not self.history:
            self.summary = "No conversation history yet."
            return
            
        # Get recent messages
        recent = self.history[-self.summary_size:]
        
        # Create a formatted summary
        summary_parts = []
        for entry in recent:
            speaker = entry['speaker']
            msg = entry['msg']
            round_num = entry['round']
            summary_parts.append(f"[Round {round_num}] {speaker}: {msg}")
            
        self.summary = "\n".join(summary_parts)
    
    def get_memory(self) -> Dict[str, Any]:
        """
        Get the current memory state.
        
        Returns:
            Dict containing:
                - history: Complete conversation history
                - summary: Condensed summary of recent messages
                - stats: Speaker participation statistics
        """
        return {
            "history": list(self.history),
            "summary": self.summary,
            "stats": dict(self.speaker_statistics)
        }
        
    def get_full_transcript(self) -> str:
        """Get a formatted transcript of the entire conversation."""
        if not self.history:
            return "No conversation history."
            
        transcript = []
        for entry in self.history:
            transcript.append(
                f"[Round {entry['round']}] {entry['speaker']}: {entry['msg']}"
            )
        return "\n".join(transcript)
