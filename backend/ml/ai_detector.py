"""AI-generated content detector"""
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from typing import Tuple
import logging
import json
import os

logger = logging.getLogger(__name__)


class AIDetector:
    """Detects AI-generated content patterns"""
    
    AI_INDICATORS = {
        "sentence_patterns": [
            "I'd be happy to", "Let me explain", "It's important to note",
            "Furthermore", "Additionally", "Moreover", "In conclusion",
            "Essentially", "Ultimately", "Here's the thing", "To be clear"
        ],
        "structural_markers": [
            "Here are", "Let me break down", "The key points are",
            "First and foremost", "On one hand", "On the other hand",
            "As I mentioned", "To summarize"
        ],
        "excessive_clarity": [
            "clearly", "obviously", "simply", "basically", "essentially"
        ]
    }
    
    def __init__(self):
        self.classifier = self._init_classifier()
        self.scaler = StandardScaler()
    
    def _init_classifier(self):
        """Initialize RandomForest classifier"""
        try:
            # Load pre-trained model if exists
            clf = RandomForestClassifier(n_estimators=100, random_state=42)
            return clf
        except Exception as e:
            logger.warning(f"Could not load classifier: {e}")
            return RandomForestClassifier(n_estimators=100, random_state=42)
    
    def detect(self, text: str) -> Tuple[float, str, str]:
        """
        Detect if text is AI-generated
        
        Args:
            text: Input text to analyze
        
        Returns:
            Tuple of (probability, reason, style)
        """
        features = self._extract_features(text)
        score = self._calculate_ai_score(text, features)
        style = self._classify_style(text, score)
        reason = self._generate_reason(text, score)
        
        return score, reason, style
    
    def _extract_features(self, text: str) -> dict:
        """Extract linguistic features"""
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        words = text.split()
        
        return {
            "sentence_count": len(sentences),
            "avg_sentence_length": len(words) / len(sentences) if sentences else 0,
            "word_count": len(words),
            "sentence_length_variance": np.var([len(s.split()) for s in sentences]) if sentences else 0,
            "unique_word_ratio": len(set(words)) / len(words) if words else 0,
            "punctuation_ratio": count_punctuation(text) / len(text) if text else 0,
            "formal_tone": count_formal_indicators(text),
            "ai_pattern_count": count_ai_patterns(text),
        }
    
    def _calculate_ai_score(self, text: str, features: dict) -> float:
        """Calculate probability that text is AI-generated"""
        score = 0
        text_lower = text.lower()
        
        # Check AI patterns
        ai_pattern_count = sum(
            text_lower.count(pattern.lower()) 
            for patterns in self.AI_INDICATORS.values() 
            for pattern in patterns
        )
        if ai_pattern_count > 5:
            score += 0.3
        
        # Check sentence uniformity
        if features["sentence_length_variance"] < 10:  # Too uniform
            score += 0.2
        
        # Check over-explanation
        if "clearly" in text_lower or "obviously" in text_lower:
            score += 0.15
        
        # Check structural markers
        structural_markers = [m for m in self.AI_INDICATORS["structural_markers"] if m.lower() in text_lower]
        if len(structural_markers) > 3:
            score += 0.2
        
        # Check for personal perspective
        personal_indicators = ["I think", "I believe", "my experience", "in my", "I've learned"]
        if not any(ind.lower() in text_lower for ind in personal_indicators):
            score += 0.1
        
        # Check word variety
        if features["unique_word_ratio"] > 0.8:  # Too varied (unnatural)
            score += 0.05
        
        return min(1.0, max(0.0, score))
    
    def _classify_style(self, text: str, score: float) -> str:
        """Classify AI style"""
        text_lower = text.lower()
        
        if score < 0.3:
            return "Human-like"
        
        # Detect specific AI patterns
        chatgpt_markers = ["I'd be happy to", "As an AI", "I appreciate", "feel free to"]
        gemini_markers = ["Let me explain", "Here's my take", "fundamentally", "crucially"]
        
        chatgpt_count = sum(1 for m in chatgpt_markers if m.lower() in text_lower)
        gemini_count = sum(1 for m in gemini_markers if m.lower() in text_lower)
        
        if chatgpt_count > gemini_count:
            return "ChatGPT-like"
        elif gemini_count > chatgpt_count:
            return "Gemini-like"
        elif score > 0.6:
            return "ChatGPT-like"  # Default for high AI probability
        else:
            return "Mixed"
    
    def _generate_reason(self, text: str, score: float) -> str:
        """Generate explanation for AI detection"""
        text_lower = text.lower()
        reasons = []
        
        if score < 0.3:
            return "Response shows natural language patterns consistent with human writing"
        
        # Analyze patterns
        if any(pattern.lower() in text_lower for pattern in self.AI_INDICATORS["sentence_patterns"]):
            reasons.append("Uses formal transition phrases common in AI text")
        
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        if sentences and np.var([len(s.split()) for s in sentences]) < 10:
            reasons.append("Sentences have uniform length")
        
        if any(exp in text_lower for exp in ["clearly", "obviously"]):
            reasons.append("Excessive use of clarity markers")
        
        personal_indicators = ["I think", "I believe", "my experience", "I've", "I faced"]
        if not any(ind.lower() in text_lower for ind in personal_indicators):
            reasons.append("Lacks personal perspective or examples")
        
        return "; ".join(reasons) if reasons else "Structured and formal response pattern"


def count_punctuation(text: str) -> int:
    """Count punctuation marks"""
    return sum(1 for c in text if c in "!?;:")


def count_formal_indicators(text: str) -> int:
    """Count formal language indicators"""
    formal_words = ["furthermore", "moreover", "consequently", "therefore", "hence"]
    return sum(text.lower().count(word) for word in formal_words)


def count_ai_patterns(text: str) -> int:
    """Count AI-typical patterns"""
    patterns = [
        "I'd be happy to",
        "Let me explain",
        "It's important to note",
        "Here are",
        "Furthermore",
        "In conclusion"
    ]
    return sum(text.lower().count(pattern.lower()) for pattern in patterns)
