"""Interview answer evaluator using semantic analysis"""
import numpy as np
from sentence_transformers import SentenceTransformer, util
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)


class InterviewEvaluator:
    """Evaluates technical interview answers"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.model: Optional[SentenceTransformer] = None
        self.rubric = self._load_rubric()
    
    def _ensure_model_loaded(self):
        """Lazy load the model on first use"""
        if self.model is None:
            logger.info(f"Loading model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            logger.info(f"Model loaded successfully")
    
    def _load_rubric(self) -> Dict:
        """Load evaluation criteria"""
        return {
            "technical_accuracy": {
                "description": "Correct understanding of concepts",
                "weight": 0.25,
                "keywords": ["correct", "accurate", "valid", "proper", "right"]
            },
            "conceptual_depth": {
                "description": "Deep understanding beyond surface level",
                "weight": 0.25,
                "keywords": ["understand", "reason", "because", "explain", "mechanism"]
            },
            "clarity": {
                "description": "Clear and organized explanation",
                "weight": 0.2,
                "keywords": ["clear", "structured", "organized", "step", "simple"]
            },
            "relevance": {
                "description": "Directly addresses the question",
                "weight": 0.15,
                "keywords": ["relevant", "specific", "example", "case", "scenario"]
            },
            "completeness": {
                "description": "Covers all aspects of the question",
                "weight": 0.15,
                "keywords": ["complete", "comprehensive", "all", "cover", "include"]
            }
        }
    
    def score_answer(self, role: str, question: str, answer: str) -> Dict:
        """
        Evaluate answer across multiple dimensions
        
        Args:
            role: Job role (e.g., "Senior Backend Engineer")
            question: Interview question
            answer: Candidate's answer
        
        Returns:
            Dict with score and analysis
        """
        # Lazy load model on first use
        self._ensure_model_loaded()
        
        # Extract features
        features = self._extract_features(answer)
        
        # Calculate semantic relevance
        relevance_score = self._calculate_relevance(question, answer)
        
        # Calculate dimension scores
        scores = self._calculate_dimension_scores(answer, features)
        
        # Weighted final score
        final_score = self._calculate_final_score(scores, relevance_score)
        
        # Generate feedback
        strengths, weakness = self._generate_feedback(scores, answer)
        
        return {
            "score": round(final_score, 1),
            "strengths": strengths,
            "weakness": weakness,
            "dimension_scores": scores,
            "relevance_score": relevance_score
        }
    
    def _extract_features(self, answer: str) -> Dict:
        """Extract linguistic features from answer"""
        sentences = [s.strip() for s in answer.split(".") if s.strip()]
        words = answer.split()
        
        return {
            "word_count": len(words),
            "sentence_count": len(sentences),
            "avg_sentence_length": len(words) / len(sentences) if sentences else 0,
            "has_examples": any(keyword in answer.lower() for keyword in ["example", "for instance", "such as"]),
            "has_explanation": any(keyword in answer.lower() for keyword in ["because", "reason", "due to"]),
            "vocabulary_richness": len(set(words)) / len(words) if words else 0,
        }
    
    def _calculate_relevance(self, question: str, answer: str) -> float:
        """Calculate semantic relevance using sentence transformers"""
        try:
            self._ensure_model_loaded()
            q_embedding = self.model.encode(question, convert_to_tensor=True)
            a_embedding = self.model.encode(answer, convert_to_tensor=True)
            similarity = float(util.cos_sim(q_embedding, a_embedding))
            return max(0, min(1, similarity))  # Clamp to [0, 1]
        except Exception as e:
            logger.warning(f"Relevance calculation failed: {e}")
            return 0.5
    
    def _calculate_dimension_scores(self, answer: str, features: Dict) -> Dict:
        """Calculate scores for each evaluation dimension"""
        answer_lower = answer.lower()
        
        return {
            "technical_accuracy": self._score_technical_accuracy(answer_lower, features),
            "conceptual_depth": self._score_conceptual_depth(answer_lower, features),
            "clarity": self._score_clarity(answer_lower, features),
            "relevance": self._score_relevance(features),
            "completeness": self._score_completeness(answer_lower, features)
        }
    
    def _score_technical_accuracy(self, answer: str, features: Dict) -> float:
        """Score technical correctness"""
        score = 5  # Base score
        
        if features["word_count"] > 100:
            score += 2
        if features["has_examples"]:
            score += 1
        if "error" in answer or "exception" in answer or "edge case" in answer:
            score += 2
        
        return min(10, score)
    
    def _score_conceptual_depth(self, answer: str, features: Dict) -> float:
        """Score depth of understanding"""
        score = 5
        
        if features["has_explanation"]:
            score += 2
        if any(keyword in answer for keyword in ["architecture", "design pattern", "algorithm", "abstraction"]):
            score += 2
        if features["vocabulary_richness"] > 0.7:
            score += 1
        
        return min(10, score)
    
    def _score_clarity(self, answer: str, features: Dict) -> float:
        """Score clarity of explanation"""
        score = 5
        
        if 10 < features["avg_sentence_length"] < 30:
            score += 2
        if features["sentence_count"] > 5:
            score += 1
        if any(keyword in answer for keyword in ["first", "then", "next", "finally", "step"]):
            score += 2
        
        return min(10, score)
    
    def _score_relevance(self, features: Dict) -> float:
        """Score relevance to question"""
        score = 5
        if features["has_examples"]:
            score += 3
        if features["word_count"] > 50:
            score += 2
        return min(10, score)
    
    def _score_completeness(self, answer: str, features: Dict) -> float:
        """Score completeness"""
        score = 5
        
        if features["word_count"] > 150:
            score += 3
        if features["sentence_count"] > 8:
            score += 1
        if any(keyword in answer for keyword in ["also", "additionally", "furthermore"]):
            score += 1
        
        return min(10, score)
    
    def _calculate_final_score(self, scores: Dict, relevance: float) -> float:
        """Calculate weighted final score"""
        weights = {
            "technical_accuracy": 0.25,
            "conceptual_depth": 0.25,
            "clarity": 0.2,
            "relevance": 0.15,
            "completeness": 0.15
        }
        
        weighted_score = sum(scores[dim] * weights[dim] for dim in scores)
        final_score = (weighted_score * 0.9) + (relevance * 10 * 0.1)
        
        return min(10, max(0, final_score))
    
    def _generate_feedback(self, scores: Dict, answer: str) -> tuple:
        """Generate strength and weakness feedback"""
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        strength = f"good {sorted_scores[0][0].replace('_', ' ')}"
        weakness = f"needs improvement in {sorted_scores[-1][0].replace('_', ' ')}"
        
        # Add context
        if sorted_scores[0][1] < 6:
            strength = "some clarity in structure"
        
        if "example" not in answer.lower():
            weakness = "lack of concrete examples"
        
        return strength, weakness
