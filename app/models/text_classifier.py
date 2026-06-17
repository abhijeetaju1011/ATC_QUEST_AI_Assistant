class TextClassifier:
    def __init__(self):
        pass
    
    def classify_topic(self, text):
        text = text.lower()
        
        doubt_words = ['how', 'what', 'why', 'solve', 'problem', 'help', 'doubt']
        if any(word in text for word in doubt_words):
            return {"topic": "doubt", "confidence": 0.85, "needs_review": False}
        
        assignment_words = ['assignment', 'submit', 'homework', 'project', 'deadline']
        if any(word in text for word in assignment_words):
            return {"topic": "assignment", "confidence": 0.90, "needs_review": False}
        
        admin_words = ['exam', 'schedule', 'fee', 'attendance', 'holiday']
        if any(word in text for word in admin_words):
            return {"topic": "admin", "confidence": 0.80, "needs_review": False}
        
        return {"topic": "other", "confidence": 0.50, "needs_review": True}
    
    def check_spam(self, text):
        text = text.lower()
        
        spam_words = ['buy now', 'click here', 'win', 'lottery', 'free money', 'cheap', 'offer']
        spam_count = sum(1 for word in spam_words if word in text)
        
        if spam_count >= 2:
            return {"is_spam": True, "confidence": 0.90, "needs_review": False}
        elif spam_count == 1:
            return {"is_spam": True, "confidence": 0.60, "needs_review": True}
        else:
            return {"is_spam": False, "confidence": 0.95, "needs_review": False}
    
    def check_toxic(self, text):
        text = text.lower()
        
        toxic_words = ['stupid', 'idiot', 'useless', 'hate', 'dumb', 'ugly', 'shut up', 'fool']
        toxic_count = sum(1 for word in toxic_words if word in text)
        
        if toxic_count >= 1:
            return {"is_toxic": True, "confidence": 0.85, "needs_review": False}
        else:
            return {"is_toxic": False, "confidence": 0.95, "needs_review": False}