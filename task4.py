def generate_text(prompt):
    # Initialize the text generation pipeline
    generator = pipeline('text-generation', model='gpt2')
    set_seed(42)
    
    # Generate text based on the prompt
    sequences = generator(prompt, max_length=150, num_return_sequences=1)
    
    return sequences['generated_text']

if __name__ == "__main__":
    user_prompt = "The future of artificial intelligence in healthcare is"
    print(generate_text(user_prompt))