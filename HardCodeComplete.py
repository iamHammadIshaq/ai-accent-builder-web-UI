# English Speaking Practice AI

import random
import re
import json
import os
from datetime import datetime
import speech_recognition as sr  # For speech recognition
import numpy as np  # For audio processing
import librosa  # For audio analysis
import difflib  # For string comparison
import pyttsx3  # Always import pyttsx3 for fallback

# Define USE_COQUI_TTS as a global variable
USE_COQUI_TTS = False

# Try to import TTS, fallback to pyttsx3
try:
    from TTS.api import TTS
    USE_COQUI_TTS = True
    print("Using Coqui TTS for more realistic voices")
except ImportError:
    USE_COQUI_TTS = False
    print("Using pyttsx3 for text-to-speech")

class EnglishSpeakingAI:
    def __init__(self):
        global USE_COQUI_TTS
        
        self.user_name = ""
        self.proficiency_level = "beginner"  # Options: beginner, intermediate, advanced
        self.session_history = []
        self.speech_recognizer = sr.Recognizer()
        
        # Initialize TTS engine
        if USE_COQUI_TTS:
            try:
                # Use a female voice model - checking for available models first
                tts = TTS()
                available_models = tts.list_models()
                # Look for female voice models
                female_models = [model for model in available_models if 
                               ("female" in model.lower() or 
                                "ljspeech" in model.lower() or  # LJSpeech is a female voice
                                "jenny" in model.lower() or
                                "amy" in model.lower() or
                                "lady" in model.lower())]
                
                if female_models:
                    # Prefer Indian female voice if available
                    indian_female_models = [model for model in female_models if "indian" in model.lower()]
                    if indian_female_models:
                        self.tts = TTS(model_name=indian_female_models[0])
                        print(f"Using Indian female voice model: {indian_female_models[0]}")
                    else:
                        self.tts = TTS(model_name=female_models[0])
                        print(f"Using female voice model: {female_models[0]}")
                else:
                    # Default to general model if no female voice found
                    self.tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")
                    print("Using default female voice model")
            except Exception as e:
                print(f"Error initializing Coqui TTS: {e}")
                print("Falling back to pyttsx3")
                USE_COQUI_TTS = False
                self.text_to_speech = pyttsx3.init()
                # Set female voice in pyttsx3
                voices = self.text_to_speech.getProperty('voices')
                for voice in voices:
                    if "female" in voice.name.lower():
                        self.text_to_speech.setProperty('voice', voice.id)
                        print(f"Using female voice: {voice.name}")
                        break
        else:
            self.text_to_speech = pyttsx3.init()
            # Set female voice in pyttsx3
            voices = self.text_to_speech.getProperty('voices')
            for voice in voices:
                if "female" in voice.name.lower():
                    self.text_to_speech.setProperty('voice', voice.id)
                    print(f"Using female voice: {voice.name}")
                    break
            
        self.conversation_topics = self._load_conversation_topics()
        self.pronunciation_challenges = self._load_pronunciation_challenges()
        self.speaking_exercises = self._load_speaking_exercises()
        
    def _load_conversation_topics(self):
        return {
            "beginner": [
                {"topic": "introductions", "questions": [
                    "Can you introduce yourself?",
                    "What do you like to do in your free time?",
                    "Tell me about your family."
                ]},
                {"topic": "daily routine", "questions": [
                    "What time do you usually wake up?",
                    "What do you eat for breakfast?",
                    "How do you get to work or school?"
                ]},
                {"topic": "weather", "questions": [
                    "What's the weather like today?",
                    "What's your favorite season?",
                    "What do you like to do when it rains?"
                ]}
            ],
            "intermediate": [
                {"topic": "travel experiences", "questions": [
                    "What's the most interesting place you've visited?",
                    "Describe your ideal vacation.",
                    "What do you like to do when traveling to a new place?"
                ]},
                {"topic": "food and cooking", "questions": [
                    "What's your favorite dish to cook?",
                    "Explain how to make a simple dish from your culture.",
                    "Do you prefer eating at home or at restaurants? Why?"
                ]},
                {"topic": "technology", "questions": [
                    "How do you use technology in your daily life?",
                    "How have smartphones changed society?",
                    "What technology do you find most useful?"
                ]}
            ],
            "advanced": [
                {"topic": "cultural differences", "questions": [
                    "Describe some cultural differences you've experienced.",
                    "How does culture influence language?",
                    "What aspects of your culture do you find most meaningful?"
                ]},
                {"topic": "environmental issues", "questions": [
                    "What environmental problems concern you most?",
                    "What can individuals do to help the environment?",
                    "How has climate change affected your region?"
                ]},
                {"topic": "career development", "questions": [
                    "What skills are most important in your field?",
                    "How do you think work will change in the next decade?",
                    "Describe your ideal work environment."
                ]}
            ]
        }
    
    def _load_pronunciation_challenges(self):
        return {
            "beginner": [
                {"focus": "th sounds", "words": ["think", "this", "three", "mother", "breath"]},
                {"focus": "r vs l", "words": ["rice", "light", "correct", "play", "grow"]},
                {"focus": "short vowels", "words": ["sit", "set", "sat", "hot", "cut"]}
            ],
            "intermediate": [
                {"focus": "consonant clusters", "words": ["strengths", "sixths", "texts", "products", "scripts"]},
                {"focus": "word stress", "words": ["photograph", "photographer", "photographic", "necessary", "development"]},
                {"focus": "silent letters", "words": ["knife", "psychology", "island", "doubt", "castle"]}
            ],
            "advanced": [
                {"focus": "reduction & linking", "phrases": ["Want to go?", "Did you eat yet?", "What are you doing?"]},
                {"focus": "intonation patterns", "phrases": ["Really?", "I'd love to.", "Is that right?", "You don't say!"]},
                {"focus": "difficult words", "words": ["particularly", "entrepreneurial", "statistics", "specifically", "philosophical"]}
            ]
        }
    
    def _load_speaking_exercises(self):
        return {
            "beginner": [
                {"type": "repetition", "phrases": [
                    "Nice to meet you.",
                    "How are you doing today?",
                    "I would like a coffee, please.",
                    "Excuse me, where is the bathroom?",
                    "Could you please speak more slowly?"
                ]},
                {"type": "question-answer", "pairs": [
                    {"question": "What's your name?", "answer": "My name is [your name]."},
                    {"question": "Where are you from?", "answer": "I'm from [your country]."},
                    {"question": "What do you do?", "answer": "I'm a [your occupation]."},
                    {"question": "Do you like learning English?", "answer": "Yes, I enjoy learning English."}
                ]}
            ],
            "intermediate": [
                {"type": "description", "prompts": [
                    "Describe your hometown.",
                    "Talk about your favorite movie.",
                    "Explain how to cook your favorite dish.",
                    "Describe a person who has influenced you."
                ]},
                {"type": "opinion", "topics": [
                    "Do you think social media is good or bad for society?",
                    "Is it better to live in the city or countryside?",
                    "Should education focus more on practical skills?"
                ]}
            ],
            "advanced": [
                {"type": "debate", "topics": [
                    "Should higher education be free for everyone?",
                    "Is technology making us more or less connected?",
                    "Should governments prioritize environmental protection over economic growth?"
                ]},
                {"type": "storytelling", "prompts": [
                    "Tell a story about a challenging experience and what you learned.",
                    "Describe a significant event that changed your perspective on life.",
                    "Imagine you could travel anywhere in time - describe your journey."
                ]}
            ]
        }
    
    def start_session(self):
        """Start a new learning session"""
        print("Welcome to the English Speaking Practice AI!")
        self.user_name = input("What's your name? ")
        self.speak(f"Nice to meet you, {self.user_name}!")
        
        level = input("What's your English level? (beginner/intermediate/advanced): ").lower()
        if level in ["beginner", "intermediate", "advanced"]:
            self.proficiency_level = level
        else:
            self.speak("I didn't recognize that level. I'll set you as a beginner by default.")
            self.proficiency_level = "beginner"
        
        self.speak(f"Great! I'll tailor speaking activities for {self.proficiency_level} level.")
        self.main_menu()
    
    def speak(self, text):
        """Use text-to-speech to speak the given text"""
        global USE_COQUI_TTS
        
        print(f"AI: {text}")
        
        if USE_COQUI_TTS:
            try:
                wav_file = "temp_speech.wav"
                self.tts.tts_to_file(text=text, file_path=wav_file)
                # Play the audio file
                os.system(f"start {wav_file}")
                # Add a small delay to let the audio finish before continuing
                import time
                time.sleep(len(text.split()) * 0.3)  # Rough estimate of speech duration
            except Exception as e:
                print(f"TTS error: {e}. Falling back to pyttsx3")
                fallback_tts = pyttsx3.init()
                fallback_tts.say(text)
                fallback_tts.runAndWait()
        else:
            self.text_to_speech.say(text)
            self.text_to_speech.runAndWait()
    
    def listen(self, prompt=None, timeout=5):
        """Listen for user's speech input and convert to text"""
        if prompt:
            self.speak(prompt)
        
        with sr.Microphone() as source:
            print("Listening...")
            self.speech_recognizer.adjust_for_ambient_noise(source)
            try:
                audio = self.speech_recognizer.listen(source, timeout=timeout)
                print("Processing speech...")
                text = self.speech_recognizer.recognize_google(audio)
                print(f"You said: {text}")
                
                # Display processed text in a more visible format
                print("\n" + "="*50)
                print("SPEECH CONVERTED TO TEXT:")
                print(text)
                print("="*50 + "\n")
                
                return text
            except sr.WaitTimeoutError:
                self.speak("I didn't hear anything. Let's try again.")
                return None
            except sr.UnknownValueError:
                self.speak("I couldn't understand what you said. Please try again.")
                return None
            except sr.RequestError:
                print("Speech recognition service unavailable. Check your internet connection.")
                return None
    
    def main_menu(self):
        """Display the main menu of options"""
        while True:
            self.speak("\nMain Menu - What would you like to practice today?")
            print("\n===== MAIN MENU =====")
            print("1. Conversation Practice")
            print("2. Pronunciation Training")
            print("3. Speaking Exercises")
            print("4. Shadowing Practice")
            print("5. Role-playing Scenarios")
            print("6. Change Proficiency Level")
            print("7. View Progress")
            print("8. Exit")
            
            choice = input("\nChoose an option (1-8): ")
            
            if choice == "1":
                self.conversation_practice()
            elif choice == "2":
                self.pronunciation_training()
            elif choice == "3":
                self.speaking_exercises_practice()
            elif choice == "4":
                self.shadowing_practice()
            elif choice == "5":
                self.role_playing()
            elif choice == "6":
                self.change_level()
            elif choice == "7":
                self.view_progress()
            elif choice == "8":
                self.speak(f"Goodbye, {self.user_name}! Keep practicing your English speaking!")
                break
            else:
                self.speak("Invalid option. Please try again.")
    
    def conversation_practice(self):
        """Practice conversation on specific topics"""
        self.speak("\nLet's practice having a conversation!")
        
        # Select a random topic appropriate for the user's level
        topics = self.conversation_topics[self.proficiency_level]
        topic_data = random.choice(topics)
        
        self.speak(f"We'll talk about: {topic_data['topic']}.")
        self.speak("I'll ask you some questions. Try to answer in complete sentences.")
        
        for question in topic_data['questions']:
            self.speak(question)
            response = self.listen()
            
            if response:
                feedback = self._analyze_speaking_response(response)
                self.speak(feedback)
                
                # Log this interaction
                self.session_history.append({
                    "activity": "conversation",
                    "topic": topic_data['topic'],
                    "question": question,
                    "response": response,
                    "feedback": feedback,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        self.speak("Great job with that conversation practice!")
    
    def _analyze_speaking_response(self, text):
        """Analyze user's spoken response for feedback"""
        # This is a simplified version - a real system would use more sophisticated NLP
        
        # Count words as a basic metric
        word_count = len(text.split())
        
        # Very basic analysis
        if word_count < 3:
            return "Try to expand your answer with more details."
        elif word_count < 5:
            return "Good start. Can you add a bit more to your response?"
        elif word_count > 15:
            return "Excellent! You provided a detailed response."
        else:
            return "Good answer. You're expressing yourself clearly."
    
    def pronunciation_training(self):
        """Practice pronunciation of specific sounds and words"""
        self.speak("\nLet's work on your pronunciation!")
        
        # Select a pronunciation challenge appropriate for the user's level
        challenges = self.pronunciation_challenges[self.proficiency_level]
        challenge = random.choice(challenges)
        
        self.speak(f"We'll focus on {challenge['focus']}.")
        
        if 'words' in challenge:
            practice_items = challenge['words']
            item_type = "words"
        else:
            practice_items = challenge['phrases']
            item_type = "phrases"
        
        self.speak(f"I'll say each {item_type[:-1]}, then you repeat it. I'll give you feedback.")
        
        for item in practice_items:
            # Model pronunciation
            self.speak(f"Listen: {item}")
            
            # User repeats
            spoken_response = self.listen("Now you try:")
            
            if spoken_response:
                # Provide feedback on pronunciation
                similarity = self._check_pronunciation_similarity(item, spoken_response)
                
                if similarity > 0.8:
                    feedback = "Excellent pronunciation!"
                elif similarity > 0.6:
                    feedback = f"Good try! Pay attention to how I pronounce '{item}'."
                    self.speak(item)  # Repeat the model again
                else:
                    feedback = f"Let's try again. Listen carefully: {item}"
                    self.speak(item)  # Repeat the model again
                    # Give another chance
                    second_try = self.listen("Now you try again:")
                    if second_try:
                        new_similarity = self._check_pronunciation_similarity(item, second_try)
                        if new_similarity > similarity:
                            feedback = "That's better! Keep practicing."
                        else:
                            feedback = f"This one is challenging. Keep practicing '{item}'."
                
                self.speak(feedback)
                
                # Log this interaction
                self.session_history.append({
                    "activity": "pronunciation",
                    "focus": challenge['focus'],
                    "item": item,
                    "response": spoken_response,
                    "similarity_score": similarity,
                    "feedback": feedback,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        self.speak("Great job with pronunciation practice! Regular practice will help you improve.")
    
    def _check_pronunciation_similarity(self, expected, actual):
        """
        Check similarity between expected word/phrase and what the user said
        In a real implementation, this would use phonetic comparison and prosody analysis
        """
        # Using string similarity as a simple substitute
        # A real system would analyze phonemes and acoustic features
        return difflib.SequenceMatcher(None, expected.lower(), actual.lower()).ratio()
    
    def speaking_exercises_practice(self):
        """Practice various speaking exercises"""
        self.speak("\nTime for speaking exercises!")
        
        # Select exercises appropriate for the user's level
        exercises = self.speaking_exercises[self.proficiency_level]
        exercise = random.choice(exercises)
        
        exercise_type = exercise["type"]
        self.speak(f"We'll do a {exercise_type} exercise.")
        
        if exercise_type == "repetition":
            self.speak("I'll say a phrase, and you repeat it exactly.")
            for phrase in exercise["phrases"]:
                self.speak(f"Repeat after me: {phrase}")
                response = self.listen()
                if response:
                    similarity = self._check_pronunciation_similarity(phrase, response)
                    if similarity > 0.8:
                        feedback = "Excellent repetition!"
                    elif similarity > 0.6:
                        feedback = "Good try! Let's practice again."
                        self.speak(phrase)
                    else:
                        feedback = "That was challenging. Let's try once more."
                        self.speak(phrase)
                    
                    self.speak(feedback)
                    
                    # Log this interaction
                    self.session_history.append({
                        "activity": "speaking_exercise",
                        "type": "repetition",
                        "phrase": phrase,
                        "response": response,
                        "similarity": similarity,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
        
        elif exercise_type == "question-answer":
            self.speak("I'll ask a question, and you respond with the suggested answer.")
            for pair in exercise["pairs"]:
                self.speak(f"Question: {pair['question']}")
                self.speak(f"Suggested answer format: {pair['answer']}")
                response = self.listen("Your answer:")
                
                if response:
                    # Check if response matches pattern
                    expected_pattern = pair["answer"].split("[")[0].strip()
                    if expected_pattern.lower() in response.lower():
                        feedback = "Great job using the correct pattern!"
                    else:
                        feedback = f"Try to follow the pattern: {pair['answer']}"
                    
                    self.speak(feedback)
                    
                    # Log this interaction
                    self.session_history.append({
                        "activity": "speaking_exercise",
                        "type": "question-answer",
                        "question": pair['question'],
                        "suggested_answer": pair['answer'],
                        "response": response,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
        
        elif exercise_type in ["description", "opinion", "debate", "storytelling"]:
            prompts = exercise.get("prompts") or exercise.get("topics")
            prompt = random.choice(prompts)
            
            self.speak(f"Your task: {prompt}")
            self.speak("Take a moment to organize your thoughts, then speak for about 30-60 seconds.")
            self.speak("Press Enter when you're ready to start speaking.")
            input()
            
            response = self.listen("I'm listening to your response:", timeout=60)
            
            if response:
                word_count = len(response.split())
                
                if word_count < 10:
                    feedback = "That was quite brief. Try to elaborate more next time."
                elif word_count < 25:
                    feedback = "Good start. With practice, you'll be able to speak for longer periods."
                else:
                    feedback = "Excellent job! You expressed yourself well."
                
                self.speak(feedback)
                
                # Log this interaction
                self.session_history.append({
                    "activity": "speaking_exercise",
                    "type": exercise_type,
                    "prompt": prompt,
                    "response": response,
                    "word_count": word_count,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        self.speak("Great job with the speaking exercises!")
    
    def shadowing_practice(self):
        """Practice shadowing (repeating speech immediately after hearing it)"""
        self.speak("\nLet's practice shadowing - this helps with natural rhythm and intonation.")
        
        # Passages appropriate for different levels
        passages = {
            "beginner": "Today is a beautiful day. The sun is shining brightly. I think I will go for a walk in the park. Maybe I will see some birds and squirrels.",
            "intermediate": "Learning a new language requires consistent practice and patience. It's important to immerse yourself in the language as much as possible. Try to speak with native speakers whenever you can.",
            "advanced": "The acquisition of language is a complex cognitive process that varies among individuals. Factors such as motivation, exposure, and learning strategies significantly impact one's linguistic development. Research suggests that regular practice with authentic materials yields optimal results."
        }
        
        passage = passages[self.proficiency_level]
        
        self.speak("I'll read a passage sentence by sentence. Try to repeat each sentence immediately after me, matching my speed and intonation.")
        
        sentences = passage.split('. ')
        for sentence in sentences:
            if not sentence.endswith('.'):
                sentence += '.'
            
            self.speak(sentence)
            response = self.listen()
            
            if response:
                similarity = self._check_pronunciation_similarity(sentence, response)
                
                if similarity > 0.8:
                    feedback = "Excellent shadowing!"
                elif similarity > 0.6:
                    feedback = "Good try! Pay attention to the rhythm."
                else:
                    feedback = "Shadowing can be challenging. Let's try again."
                    self.speak(sentence)
                
                self.speak(feedback)
                
                # Log this interaction
                self.session_history.append({
                    "activity": "shadowing",
                    "sentence": sentence,
                    "response": response,
                    "similarity": similarity,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        self.speak("Great job with shadowing practice! This will help your speaking sound more natural.")
    
    def role_playing(self):
        """Practice role-playing common scenarios"""
        self.speak("\nLet's practice role-playing!")
        
        # Scenarios appropriate for different levels
        scenarios = {
            "beginner": [
                {"title": "At a restaurant", "roles": ["customer", "waiter"], 
                 "script": [
                    {"role": "waiter", "line": "Good evening! Welcome to our restaurant. Do you have a reservation?"},
                    {"role": "customer", "line": "No, I don't have a reservation. Do you have a table for two?"},
                    {"role": "waiter", "line": "Yes, we have a table available. Please follow me."},
                    {"role": "customer", "line": "Thank you. Could I see the menu, please?"},
                    {"role": "waiter", "line": "Of course. Here is the menu. Today's special is grilled salmon."},
                    {"role": "customer", "line": "That sounds good. I'll have the salmon."},
                    {"role": "waiter", "line": "Excellent choice. Would you like something to drink?"},
                    {"role": "customer", "line": "Just water, please."}
                 ]},
                {"title": "At a store", "roles": ["customer", "clerk"],
                 "script": [
                    {"role": "clerk", "line": "Hello! How can I help you today?"},
                    {"role": "customer", "line": "I'm looking for a shirt in size medium."},
                    {"role": "clerk", "line": "We have several styles. Do you prefer a specific color?"},
                    {"role": "customer", "line": "I'd like a blue or green shirt."},
                    {"role": "clerk", "line": "Here are our blue and green shirts in medium. Would you like to try one on?"},
                    {"role": "customer", "line": "Yes, I'd like to try the blue one, please."},
                    {"role": "clerk", "line": "The fitting room is right over there."},
                    {"role": "customer", "line": "Thank you for your help."}
                 ]}
            ],
            "intermediate": [
                {"title": "Job interview", "roles": ["interviewer", "candidate"],
                 "script": [
                    {"role": "interviewer", "line": "Good morning. Thank you for coming in today. Could you tell me a bit about yourself?"},
                    {"role": "candidate", "line": "Good morning. I have five years of experience in marketing, specializing in digital campaigns."},
                    {"role": "interviewer", "line": "Interesting. What would you say is your greatest professional strength?"},
                    {"role": "candidate", "line": "I believe my greatest strength is my creativity combined with analytical skills."},
                    {"role": "interviewer", "line": "Could you give an example of how you've used these skills in your previous work?"},
                    {"role": "candidate", "line": "In my last position, I designed a social media campaign that increased engagement by 40%."},
                    {"role": "interviewer", "line": "That's impressive. Where do you see yourself in five years?"},
                    {"role": "candidate", "line": "I hope to develop my leadership skills and eventually lead a marketing team."}
                 ]}
            ],
            "advanced": [
                {"title": "Business negotiation", "roles": ["buyer", "seller"],
                 "script": [
                    {"role": "buyer", "line": "We're interested in your services, but your pricing is significantly higher than your competitors."},
                    {"role": "seller", "line": "Our pricing reflects the premium quality and comprehensive support we provide with our services."},
                    {"role": "buyer", "line": "I understand, but we need to justify this expense to our board. Can you offer any flexibility?"},
                    {"role": "seller", "line": "We could potentially offer a 10% discount if you commit to a two-year contract."},
                    {"role": "buyer", "line": "Two years is a long commitment. Would you consider 15% for an 18-month contract?"},
                    {"role": "seller", "line": "I could agree to 12% for 18 months, which includes priority support."},
                    {"role": "buyer", "line": "If you can include quarterly performance reviews as well, we have a deal."},
                    {"role": "seller", "line": "That's acceptable. I'll have the contract updated with these terms."}
                 ]}
            ]
        }
        
        level_scenarios = scenarios[self.proficiency_level]
        scenario = random.choice(level_scenarios)
        
        self.speak(f"Today's scenario: {scenario['title']}")
        self.speak(f"We'll practice a conversation between {' and '.join(scenario['roles'])}.")
        self.speak(f"You'll be the {scenario['roles'][1]}, and I'll be the {scenario['roles'][0]}.")
        self.speak("I'll say my line, then you respond with your line. Try to sound natural.")
        
        for i in range(0, len(scenario['script']), 2):
            # AI's turn
            ai_line = scenario['script'][i]['line']
            self.speak(ai_line)
            
            # User's turn (if there's a next line)
            if i+1 < len(scenario['script']):
                user_expected_line = scenario['script'][i+1]['line']
                self.speak(f"Your line (Try to say something like: \"{user_expected_line}\")")
                
                user_response = self.listen()
                
                if user_response:
                    similarity = self._check_pronunciation_similarity(user_expected_line, user_response)
                    
                    if similarity > 0.7:
                        feedback = "Excellent! Very natural."
                    elif similarity > 0.4:
                        feedback = "Good try! The key idea was there."
                    else:
                        feedback = "Remember, you could say something like this:"
                        self.speak(feedback)
                        self.speak(user_expected_line)
                        continue
                    
                    self.speak(feedback)
                    
                    # Log this interaction
                    self.session_history.append({
                        "activity": "role_play",
                        "scenario": scenario['title'],
                        "expected_line": user_expected_line,
                        "response": user_response,
                        "similarity": similarity,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
        
        self.speak("Great job with the role-play! This practice helps you prepare for real-life situations.")
    
    def change_level(self):
        """Change the user's proficiency level"""
        self.speak("\nLet's update your proficiency level.")
        self.speak(f"Current level: {self.proficiency_level}")
        
        level = input("Select new level (beginner/intermediate/advanced): ").lower()
        if level in ["beginner", "intermediate", "advanced"]:
            self.proficiency_level = level
            self.speak(f"Level updated to: {self.proficiency_level}")
        else:
            self.speak("Invalid level. Your level remains unchanged.")
    
    def view_progress(self):
        """Display user progress statistics"""
        self.speak("\nLet's look at your learning progress.")
        
        if not self.session_history:
            self.speak("No learning activities recorded yet.")
            return
        
        # Count activities by type
        activity_counts = {}
        for entry in self.session_history:
            activity = entry["activity"]
            activity_counts[activity] = activity_counts.get(activity, 0) + 1
        
        self.speak("Here's a summary of your activities:")
        for activity, count in activity_counts.items():
            self.speak(f"{activity}: {count} exercises")
        
        # Calculate average similarity scores for pronunciation
        pronunciation_entries = [entry for entry in self.session_history if "similarity" in entry]
        if pronunciation_entries:
            avg_similarity = sum(entry["similarity"] for entry in pronunciation_entries) / len(pronunciation_entries)
            self.speak(f"Your average pronunciation accuracy is {avg_similarity:.2%}")
        
        # In a real system, we would show more sophisticated analytics
        self.speak("Regular practice is key to improving your English speaking skills!")

# Example usage
if __name__ == "__main__":
    ai_tutor = EnglishSpeakingAI()
    ai_tutor.start_session()