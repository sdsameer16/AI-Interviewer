"""
Advanced AI Interview System - Backend Module
Handles dynamic question generation, plagiarism detection, and advanced evaluation
"""

import logging
from typing import Optional, List, Dict
import numpy as np
from sentence_transformers import util
from .evaluator import InterviewEvaluator
from .ai_detector import AIDetector

logger = logging.getLogger(__name__)


class AdvancedInterviewManager:
    """Advanced AI interview system with dynamic questions and plagiarism detection"""
    
    def __init__(self):
        """Initialize advanced interview system"""
        self.evaluator = InterviewEvaluator()
        self.ai_detector = AIDetector()
        
        # Sample question bank organized by difficulty and category
        self.question_bank = {
            "easy": [
                "Tell me about yourself and your background.",
                "What are your key strengths?",
                "What interests you about this role?",
                "Describe a project you were proud of.",
                "What are your career goals?"
            ],
            "medium": [
                "Describe a time you overcame a challenge.",
                "How do you handle working with difficult team members?",
                "Tell me about a time you failed. What did you learn?",
                "How do you stay updated with new technologies?",
                "Describe your approach to problem-solving.",
                "How do you prioritize tasks when overwhelmed?"
            ],
            "hard": [
                "Design a solution for a complex system architecture.",
                "How would you handle a critical production issue under pressure?",
                "Tell me about your experience with system design at scale.",
                "Describe a time you led a technical decision with significant impact.",
                "How do you balance technical excellence with business requirements?",
                "Describe your approach to mentoring junior developers."
            ]
        }
        
        self.interview_session = None
    
    def start_interview_session(self, role: str, difficulty: str = "medium") -> Dict:
        """
        Start a new interview session
        
        Args:
            role: Job role (e.g., "Backend Engineer", "Frontend Developer")
            difficulty: "easy", "medium", or "hard"
            
        Returns:
            Session info with first question
        """
        questions = self.question_bank.get(difficulty, self.question_bank["medium"])
        
        self.interview_session = {
            "role": role,
            "difficulty": difficulty,
            "questions": questions.copy(),
            "current_question_index": 0,
            "answers": [],
            "scores": [],
            "question_history": []
        }
        
        logger.info(f"Started interview session for {role} at {difficulty} level")
        
        return {
            "session_started": True,
            "role": role,
            "difficulty": difficulty,
            "first_question": self.get_next_question()
        }
    
    def get_next_question(self) -> Dict:
        """Get the next interview question"""
        if not self.interview_session:
            return {"error": "No active interview session"}
        
        idx = self.interview_session["current_question_index"]
        questions = self.interview_session["questions"]
        
        if idx >= len(questions):
            return {
                "question": None,
                "is_complete": True,
                "message": "Interview completed!"
            }
        
        question = questions[idx]
        self.interview_session["current_question_index"] += 1
        
        return {
            "question": question,
            "question_number": idx + 1,
            "total_questions": len(questions),
            "is_complete": False
        }
    
    def evaluate_answer_advanced(
        self, 
        answer: str, 
        question: str,
        role: str
    ) -> Dict:
        """
        Advanced evaluation with multiple metrics
        
        Args:
            answer: Candidate's answer
            question: The question asked
            role: Job role
            
        Returns:
            Comprehensive evaluation with multiple metrics
        """
        if not answer or len(answer.strip()) < 20:
            return {"error": "Answer too short (minimum 20 characters)"}
        
        try:
            # 1. Base Evaluation (Score, Strengths, Weaknesses)
            base_eval = self.evaluator.score_answer(role, question, answer)
            
            # 2. AI Detection (Plagiarism/AI-generated detection)
            ai_prob, ai_reason, style = self.ai_detector.detect(answer)
            
            # 3. Advanced Metrics
            metrics = self._calculate_advanced_metrics(answer, question, role)
            
            # 4. Communication Score
            communication_score = self._evaluate_communication(answer)
            
            # 5. Technical Depth
            technical_depth = self._evaluate_technical_depth(answer, question, role)
            
            # 6. Resume/Plagiarism Check (simulated)
            plagiarism_score = self._check_plagiarism(answer)
            
            # Combine all scores
            final_score = self._calculate_final_score(
                base_eval["score"],
                communication_score,
                technical_depth,
                ai_prob,
                plagiarism_score
            )
            
            return {
                "success": True,
                "question": question,
                "answer": answer,
                
                # Base Metrics
                "score": final_score,
                "base_score": base_eval["score"],
                "strengths": base_eval["strengths"],
                "weakness": base_eval["weakness"],
                
                # AI Detection
                "ai_probability": ai_prob,
                "ai_confidence": "High" if ai_prob > 0.6 else "Medium" if ai_prob > 0.3 else "Low",
                "ai_reason": ai_reason,
                
                # Advanced Metrics
                "communication_score": communication_score,
                "technical_depth": technical_depth,
                "plagiarism_score": plagiarism_score,
                "clarity_score": metrics.get("clarity", 0),
                "relevance_score": metrics.get("relevance", 0),
                "completeness_score": metrics.get("completeness", 0),
                
                # Detailed Feedback
                "feedback": self._generate_detailed_feedback(
                    base_eval,
                    communication_score,
                    technical_depth,
                    ai_prob,
                    plagiarism_score
                ),
                
                # Recommendations
                "recommendations": self._generate_recommendations(
                    base_eval,
                    communication_score,
                    technical_depth,
                    plagiarism_score
                ),
                
                # Avatar Prompt (for video feedback)
                "avatar_prompt": self._generate_avatar_prompt(final_score, base_eval, metrics)
            }
            
        except Exception as e:
            logger.error(f"Advanced evaluation error: {e}")
            return {"error": str(e)}
    
    def _calculate_advanced_metrics(self, answer: str, question: str, role: str) -> Dict:
        """Calculate advanced metrics for the answer"""
        words = answer.split()
        word_count = len(words)
        
        # Clarity: based on sentence complexity and length
        sentences = [s.strip() for s in answer.split('.') if s.strip()]
        avg_sentence_length = word_count / max(len(sentences), 1)
        clarity = min(100, (avg_sentence_length / 20) * 100)  # Optimal ~20 words/sentence
        
        # Relevance: keyword matching with question
        relevance = self._calculate_relevance(answer, question)
        
        # Completeness: based on answer length and structure
        completeness = min(100, (word_count / 100) * 100)  # Optimal ~100 words
        
        return {
            "clarity": clarity,
            "relevance": relevance,
            "completeness": completeness,
            "word_count": word_count,
            "sentence_count": len(sentences)
        }
    
    def _calculate_relevance(self, answer: str, question: str) -> float:
        """Calculate relevance score using semantic similarity"""
        try:
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer('all-MiniLM-L6-v2')
            
            q_embedding = model.encode(question, convert_to_tensor=True)
            a_embedding = model.encode(answer, convert_to_tensor=True)
            
            similarity = util.pytorch_cos_sim(q_embedding, a_embedding)[0][0].item()
            # Convert to 0-100 scale
            relevance_score = similarity * 100
            return min(100, relevance_score)
        except:
            return 50  # Default if model fails
    
    def _evaluate_communication(self, answer: str) -> float:
        """
        Evaluate communication quality
        - Grammar
        - Vocabulary
        - Structure
        """
        score = 70  # Base score
        
        # Check for professional vocabulary
        professional_words = [
            "implemented", "architected", "optimized", "collaborated",
            "documented", "analyzed", "designed", "developed", "managed"
        ]
        professional_count = sum(1 for word in professional_words if word.lower() in answer.lower())
        score += professional_count * 3
        
        # Check sentence structure (variety)
        sentences = answer.split('.')
        if len(sentences) > 3:
            score += 10
        
        # Check for examples/specifics
        if any(phrase in answer.lower() for phrase in ["example", "specifically", "for instance", "such as"]):
            score += 15
        
        return min(100, score)
    
    def _evaluate_technical_depth(self, answer: str, question: str, role: str) -> float:
        """Evaluate technical depth of answer"""
        score = 50  # Base score
        
        # Check for technical terms
        technical_terms = [
            "architecture", "scalability", "algorithm", "database", "API",
            "microservices", "cloud", "optimization", "caching", "deployment",
            "testing", "ci/cd", "docker", "kubernetes", "security"
        ]
        
        technical_count = sum(1 for term in technical_terms if term.lower() in answer.lower())
        score += technical_count * 5
        
        # Check for problem-solving approach
        if any(phrase in answer.lower() for phrase in ["approach", "solution", "trade-off", "consider"]):
            score += 15
        
        # Check for metrics
        if any(char.isdigit() for char in answer):
            score += 10
        
        return min(100, score)
    
    def _check_plagiarism(self, answer: str) -> float:
        """
        Check for plagiarism indicators
        Returns: 0-100 (0 = no plagiarism, 100 = high plagiarism risk)
        """
        plagiarism_score = 0
        
        # Check for common copy-paste phrases (simulated)
        common_phrases = [
            "i am a hard worker",
            "i work well with others",
            "i am a team player",
            "i am punctual and reliable"
        ]
        
        answer_lower = answer.lower()
        for phrase in common_phrases:
            if phrase in answer_lower:
                plagiarism_score += 15
        
        # Check for generic language
        generic_words = ["very", "really", "quite", "somewhat"]
        generic_count = sum(1 for word in generic_words if word in answer_lower)
        plagiarism_score += generic_count * 5
        
        # If too short or too perfect, flag as potential plagiarism
        if len(answer) < 50:
            plagiarism_score += 10
        
        return min(100, plagiarism_score)
    
    def _calculate_final_score(
        self,
        base_score: float,
        communication: float,
        technical: float,
        ai_prob: float,
        plagiarism: float
    ) -> float:
        """Calculate final weighted score"""
        # Weights
        weights = {
            "base": 0.35,
            "communication": 0.20,
            "technical": 0.25,
            "ai_penalty": 0.10,
            "plagiarism_penalty": 0.10
        }
        
        # AI penalty
        ai_penalty = ai_prob * 20  # Max -20 points
        
        # Plagiarism penalty
        plagiarism_penalty = (plagiarism / 100) * 15  # Max -15 points
        
        # Calculate weighted score
        final = (
            base_score * weights["base"] +
            communication * weights["communication"] +
            technical * weights["technical"] -
            ai_penalty * weights["ai_penalty"] -
            plagiarism_penalty * weights["plagiarism_penalty"]
        )
        
        return min(100, max(0, final))
    
    def _generate_detailed_feedback(
        self,
        base_eval: Dict,
        communication: float,
        technical: float,
        ai_prob: float,
        plagiarism: float
    ) -> str:
        """Generate detailed feedback for candidate"""
        feedback = []
        
        # Strengths
        feedback.append(f"✓ Strengths: {base_eval.get('strengths', 'Good response structure')}")
        
        # Communication feedback
        if communication > 80:
            feedback.append("✓ Excellent communication and clarity")
        elif communication > 60:
            feedback.append("• Communication could be clearer - use more specific examples")
        else:
            feedback.append("• Work on clarity and professional language")
        
        # Technical feedback
        if technical > 80:
            feedback.append("✓ Strong technical depth and understanding")
        elif technical > 60:
            feedback.append("• Add more technical details and examples")
        else:
            feedback.append("• Deepen your technical knowledge in this area")
        
        # AI detection
        if ai_prob > 0.7:
            feedback.append("⚠ Response appears potentially AI-generated. Use your own words and experiences.")
        
        # Plagiarism
        if plagiarism > 40:
            feedback.append("⚠ Some generic language detected. Personalize your answer more.")
        
        # Improvement areas
        feedback.append(f"✗ Areas to improve: {base_eval.get('weakness', 'Focus on specific examples')}")
        
        return " | ".join(feedback)
    
    def _generate_recommendations(
        self,
        base_eval: Dict,
        communication: float,
        technical: float,
        plagiarism: float
    ) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if communication < 70:
            recommendations.append("Practice speaking clearly and concisely")
            recommendations.append("Use STAR method: Situation, Task, Action, Result")
        
        if technical < 70:
            recommendations.append("Deepen technical knowledge in your domain")
            recommendations.append("Study system design patterns")
        
        if plagiarism > 30:
            recommendations.append("Practice giving authentic, personalized answers")
            recommendations.append("Use real examples from your experience")
        
        if not recommendations:
            recommendations.append("Great job! Keep practicing to maintain this level")
        
        return recommendations
    
    def _generate_avatar_prompt(self, score: float, base_eval: Dict, metrics: Dict) -> str:
        """Generate prompt for avatar video feedback"""
        score_rating = "excellent" if score > 8 else "good" if score > 6 else "average" if score > 4 else "needs improvement"
        
        prompt = (
            f"Your response shows {score_rating} understanding. "
            f"Score: {score:.1f}/10. "
            f"Strengths: {base_eval.get('strengths', 'Good structure')}. "
            f"To improve: {base_eval.get('weakness', 'Add more specific examples')}. "
            f"Keep practicing!"
        )
        
        return prompt

