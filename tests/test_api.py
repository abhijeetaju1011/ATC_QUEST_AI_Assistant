import requests
import json

BASE_URL = "http://localhost:8000"

def test_classify_question():
    print("\n📝 Testing /classify-question")
    
    test_cases = [
        ("How to solve this problem?", "doubt"),
        ("When is assignment submission?", "assignment"),
        ("What is exam schedule?", "admin"),
        ("I need help with homework", "doubt"),
    ]
    
    for text, expected in test_cases:
        try:
            response = requests.post(f"{BASE_URL}/api/classify-question", 
                                     json={"text": text})
            result = response.json()
            status = "✅" if result["topic"] == expected else "❌"
            print(f"{status} '{text[:30]}...' → {result['topic']} (Expected: {expected})")
        except Exception as e:
            print(f"❌ Error: {e}")

def test_moderate():
    print("\n🚫 Testing /moderate")
    
    test_cases = [
        ("Buy now! Get rich quick!!!", True, False),
        ("You are stupid and useless", False, True),
        ("Hello, how are you?", False, False),
    ]
    
    for text, is_spam, is_toxic in test_cases:
        try:
            response = requests.post(f"{BASE_URL}/api/moderate",
                                     json={"text": text})
            result = response.json()
            spam_ok = result["is_spam"] == is_spam
            toxic_ok = result["is_toxic"] == is_toxic
            status = "✅" if (spam_ok and toxic_ok) else "❌"
            print(f"{status} '{text[:30]}...' → Spam: {result['is_spam']}, Toxic: {result['is_toxic']}")
        except Exception as e:
            print(f"❌ Error: {e}")

def test_weak_topics():
    print("\n📊 Testing /weak-topics")
    
    for student_id in [1, 2, 3]:
        try:
            response = requests.get(f"{BASE_URL}/api/weak-topics/{student_id}")
            result = response.json()
            if "error" not in result:
                print(f"✅ Student {student_id} ({result['student_name']}): {len(result['weak_topics'])} weak topics")
            else:
                print(f"❌ Student {student_id}: {result['error']}")
        except Exception as e:
            print(f"❌ Error: {e}")

def test_recommendations():
    print("\n🎯 Testing /recommendations")
    
    for student_id in [1, 2, 3]:
        try:
            response = requests.get(f"{BASE_URL}/api/recommendations/{student_id}")
            result = response.json()
            if "error" not in result:
                print(f"✅ Student {student_id}: {len(result['recommendations'])} recommendations")
            else:
                print(f"❌ Student {student_id}: {result['error']}")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("🧪 Running API Tests")
    print("=" * 50)
    print("⚠️ Make sure server is running on http://localhost:8000")
    
    try:
        test_classify_question()
        test_moderate()
        test_weak_topics()
        test_recommendations()
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Server is not running!")
        print("Please run 'python run.py' first")