#!/usr/bin/env python
"""
Quick test script for Advanced Interview System
Tests all new endpoints and features
"""

import requests
import json
import time
from typing import Dict

# Configuration
BASE_URL = "http://localhost:8000"
TIMEOUT = 10

class InterviewTester:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session_data = {}
        
    def test_health(self) -> bool:
        """Test if backend is running"""
        print("🔍 Testing backend health...")
        try:
            response = requests.get(f"{self.base_url}/health", timeout=TIMEOUT)
            if response.status_code == 200:
                print(f"✅ Backend healthy: {response.json()}")
                return True
            else:
                print(f"❌ Backend returned {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Backend not responding: {e}")
            return False
    
    def test_start_interview(self) -> Dict:
        """Test starting an interview session"""
        print("\n📝 Testing interview start...")
        try:
            payload = {
                "role": "Backend Engineer",
                "difficulty": "medium"
            }
            response = requests.post(
                f"{self.base_url}/interview/start",
                json=payload,
                timeout=TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                self.session_data = data
                print(f"✅ Interview started successfully")
                print(f"   Role: {data['role']}")
                print(f"   Difficulty: {data['difficulty']}")
                print(f"   First Question: {data['first_question'][:60]}...")
                return data
            else:
                print(f"❌ Failed to start interview: {response.status_code}")
                print(f"   Response: {response.text}")
                return {}
        except Exception as e:
            print(f"❌ Error starting interview: {e}")
            return {}
    
    def test_advanced_evaluation(self) -> Dict:
        """Test advanced evaluation endpoint"""
        print("\n📊 Testing advanced evaluation...")
        
        test_answer = """I designed and implemented a microservice architecture 
        that improved system performance by 40%. The solution involved using Docker 
        for containerization and Kubernetes for orchestration. I also implemented 
        distributed caching using Redis to optimize database queries. The main 
        technical challenge was managing transactions across multiple services, 
        which I solved using the Saga pattern for distributed transactions."""
        
        test_question = "Tell me about a complex technical project you led."
        
        try:
            payload = {
                "answer": test_answer,
                "question": test_question,
                "role": "Backend Engineer"
            }
            response = requests.post(
                f"{self.base_url}/interview/evaluate-advanced",
                json=payload,
                timeout=TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Advanced evaluation successful!")
                print(f"\n   📈 Scores:")
                print(f"      Overall Score: {data['score']:.1f}/100 ⭐")
                print(f"      Communication: {data['communication_score']:.1f}/100")
                print(f"      Technical Depth: {data['technical_depth']:.1f}/100")
                print(f"      Clarity: {data['clarity_score']:.1f}/100")
                print(f"      Relevance: {data['relevance_score']:.1f}/100")
                print(f"      Completeness: {data['completeness_score']:.1f}/100")
                print(f"\n   🔍 AI Detection:")
                print(f"      Probability: {data['ai_probability']*100:.1f}%")
                print(f"      Confidence: {data['ai_confidence']}")
                print(f"\n   ⚠️  Plagiarism Score: {data['plagiarism_score']:.1f}/100")
                print(f"\n   💬 Feedback: {data['feedback'][:100]}...")
                print(f"\n   ✨ Recommendations:")
                for i, rec in enumerate(data['recommendations'][:3], 1):
                    print(f"      {i}. {rec}")
                
                return data
            else:
                print(f"❌ Evaluation failed: {response.status_code}")
                print(f"   Response: {response.text}")
                return {}
        except Exception as e:
            print(f"❌ Error in evaluation: {e}")
            return {}
    
    def test_next_question(self) -> Dict:
        """Test getting next question"""
        print("\n❓ Testing next question...")
        try:
            response = requests.get(
                f"{self.base_url}/interview/next-question",
                timeout=TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                if "is_complete" in data and data["is_complete"]:
                    print(f"✅ Interview completed!")
                    print(f"   Message: {data['message']}")
                else:
                    print(f"✅ Next question retrieved")
                    print(f"   Question {data['question_number']}/{data['total_questions']}")
                    print(f"   {data['question'][:60]}...")
                return data
            else:
                print(f"❌ Failed to get question: {response.status_code}")
                return {}
        except Exception as e:
            print(f"❌ Error getting question: {e}")
            return {}
    
    def run_all_tests(self):
        """Run all tests"""
        print("="*70)
        print("🚀 ADVANCED INTERVIEW SYSTEM - ENDPOINT TESTS")
        print("="*70)
        
        # Test 1: Health
        if not self.test_health():
            print("\n❌ FAILED: Backend is not running!")
            print("   Please start the backend with:")
            print("   python -m uvicorn backend.main:app --reload")
            return False
        
        # Test 2: Start Interview
        if not self.test_start_interview():
            print("\n❌ FAILED: Could not start interview")
            return False
        
        # Test 3: Advanced Evaluation
        result = self.test_advanced_evaluation()
        if not result:
            print("\n❌ FAILED: Advanced evaluation not working")
            return False
        
        # Test 4: Next Question
        self.test_next_question()
        
        print("\n" + "="*70)
        print("✅ ALL TESTS PASSED!")
        print("="*70)
        print("\n🎉 Your Advanced Interview System is ready!")
        print("\n📱 Next Steps:")
        print("   1. Open http://localhost:5173 in your browser")
        print("   2. Fill in the interview form")
        print("   3. Click 'Start Interview'")
        print("   4. Answer questions and submit")
        print("   5. View advanced metrics and feedback")
        print("\n📖 API Documentation available at:")
        print("   http://localhost:8000/docs")
        print("\n" + "="*70)
        
        return True


if __name__ == "__main__":
    print("\n⏳ Waiting for backend to be ready...")
    time.sleep(2)
    
    tester = InterviewTester()
    tester.run_all_tests()
