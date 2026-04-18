print("Mood Translator")
print("----------------------------------")
print("How are you feeling today?\n")

print("Choose a mood:")
print("1. Happy")
print("2. Sad")
print("3. Tired")
print("4. Angry")

choice = input("\nEnter the number (1-4): ")

if choice == "1":
    print("\nMood detected: Happy")
    print("Color: Yellow")
    print("Message: You're feeling positive and energetic")
    print("Suggestion: Share your energy with someone")

elif choice == "2":
    print("\nMood detected: Sad")
    print("Color: Blue")
    print("Message: It's okay to feel low sometimes")
    print("Suggestion: Take a deep breath and slow down")

elif choice == "3":
    print("\nMood detected: Tired")
    print("Color: Grey")
    print("Message: You might be mentally or physically drained")
    print("Suggestion: Take some rest")

elif choice == "4":
    print("\nMood detected: Angry")
    print("Color: Red")
    print("Message: Something is bothering you")
    print("Suggestion: Pause and think before reacting")

else:
    print("\nInvalid choice. Please run again and select 1–4.")
input("\nPress Enter to exit...")