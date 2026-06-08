from ollama import Client

# Initialize Ollama client (connects to local Ollama service)
client = Client(host='http://localhost:11434')

def extract_skills(user_input):
    """
    FIRST PROMPT: Extract key skills/topics from user input
    
    Args:
        user_input (str): User's sentence about learning something
        
    Returns:
        str: Extracted skills from the AI response
    """
    
    # This is the FIRST PROMPT
    prompt = f"""Extract the key skills and topics from this sentence. 
List them as a simple comma-separated list (no bullet points, no numbering).

Sentence: {user_input}

Extract only the skills/technologies mentioned:"""
    
    print("=" * 60)
    print("STEP 1: Extracting Skills from Your Input")
    print("=" * 60)
    print(f"Your Input: {user_input}\n")
    
    # Call the Ollama API with llama3.2 model
    response = client.generate(
        model='llama3.2',
        prompt=prompt,
        stream=False  # Wait for complete response
    )
    
    # Extract the text response
    extracted_skills = response['response'].strip()
    
    print(f"Extracted Skills:\n{extracted_skills}\n")
    
    return extracted_skills


def create_learning_roadmap(extracted_skills):
    """
    SECOND PROMPT: Create learning roadmap using extracted skills
    
    This function receives the OUTPUT from extract_skills() as INPUT
    This is where PROMPT CHAINING happens!
    
    Args:
        extracted_skills (str): Skills extracted from first prompt
        
    Returns:
        str: Learning roadmap for the extracted skills
    """
    
    # This is the SECOND PROMPT
    # Notice: It uses extracted_skills which came from FIRST prompt
    prompt = f"""Create a beginner-friendly learning roadmap for someone who wants to learn: {extracted_skills}

Please format it as:
1. Week 1: [topic and what to learn]
2. Week 2: [topic and what to learn]
3. Week 3: [topic and what to learn]
4. Week 4: [topic and what to learn]

Keep explanations simple for beginners."""
    
    print("=" * 60)
    print("STEP 2: Creating Learning Roadmap (Using Extracted Skills)")
    print("=" * 60)
    print(f"Input to this step (from Step 1):\n{extracted_skills}\n")
    
    # Call Ollama API again with the extracted skills
    response = client.generate(
        model='llama3.2',
        prompt=prompt,
        stream=False
    )
    
    # Extract the roadmap
    roadmap = response['response'].strip()
    
    print(f"Your Learning Roadmap:\n{roadmap}\n")
    
    return roadmap


def main():
    """
    Main function: Demonstrates the complete prompt chaining flow
    """
    
    print("\n")
    print("🚀 PROMPT CHAINING DEMONSTRATION WITH OLLAMA")
    print("=" * 60)
    print("This program shows how AI output from Step 1 becomes input for Step 2")
    print("=" * 60 + "\n")
    
    # Get user input
    user_input = input("📝 Enter what you want to learn (e.g., 'I want to learn Python and web development with Flask'): \n> ")
    
    if not user_input.strip():
        print("❌ Please enter a valid sentence!")
        return
    
    # PROMPT CHAINING FLOW:
    # Step 1: Extract skills from user input
    extracted_skills = extract_skills(user_input)
    
    # Step 2: Use extracted skills to create roadmap
    # THIS IS THE CHAINING! The output from step 1 becomes input to step 2
    learning_roadmap = create_learning_roadmap(extracted_skills)
    
    # Print summary
    print("=" * 60)
    print("✅ PROMPT CHAINING COMPLETE!")
    print("=" * 60)
    print("\n📌 SUMMARY:")
    print(f"Original Input: {user_input}")
    print(f"\nExtracted Topics: {extracted_skills}")
    print(f"\nGenerated Roadmap:\n{learning_roadmap}")


if __name__ == "__main__":
    main()