
import nltk
import random

# Download necessary NLTK data (only needs to be done once)
# nltk.download('punkt')
# nltk.download('wordnet')

# Define a dictionary of landlord-tenant questions and answers.
# This is a simplified example and would need to be expanded for a real application.
legal_qa = {
    "What are my rights as a tenant?": [
        "Tenants have the right to a safe and habitable living environment.",
        "Tenants have the right to privacy.",
        "Tenants have the right to fair treatment under the law."
    ],
    "What are my landlord's responsibilities?": [
        "Landlords are responsible for maintaining the property in a safe and habitable condition.",
        "Landlords are responsible for making necessary repairs.",
        "Landlords are responsible for respecting tenants' privacy."
    ],
    "Can my landlord evict me?": [
        "Landlords can evict tenants for violating the lease agreement or for other legal reasons.",
        "Landlords must follow proper eviction procedures, including providing written notice.",
        "Tenants have the right to defend themselves against eviction in court."
    ],
    "What is a security deposit?": [
        "A security deposit is money paid by the tenant to the landlord to cover potential damages to the property.",
        "Landlords must return the security deposit to the tenant within a certain timeframe after the tenant moves out, minus any deductions for damages.",
        "Tenants have the right to dispute any deductions from their security deposit."
    ],
    "What happens if my landlord doesn't make repairs?": [
        "Tenants may have legal options if their landlord fails to make necessary repairs, such as withholding rent or suing the landlord.",
        "Tenants should document all repair requests and any resulting damages.",
        "It is important to consult with an attorney to understand your rights and options."
    ]
}

# Function to tokenize and normalize the user's input.
def preprocess_input(text):
    tokens = nltk.word_tokenize(text.lower())
    return tokens

# Function to find the best matching question in the knowledge base.
def find_best_match(user_input, legal_qa):
    user_tokens = preprocess_input(user_input)
    best_match = None
    max_similarity = 0

    for question in legal_qa.keys():
        question_tokens = preprocess_input(question)
        common_tokens = set(user_tokens) & set(question_tokens)
        similarity = len(common_tokens) / (len(set(user_tokens)) + len(set(question_tokens)) - len(common_tokens)) # Jaccard index

        if similarity > max_similarity:
            max_similarity = similarity
            best_match = question

    return best_match

# Function to generate a response to the user's input.
def generate_response(user_input, legal_qa):
    best_match = find_best_match(user_input, legal_qa)

    if best_match:
        return random.choice(legal_qa[best_match])
    else:
        return "I'm sorry, I don't have an answer to that question. Please rephrase or consult with a legal professional."

# Example usage:
user_query1 = "What are my responsibilities as a tenant?"
user_query2 = "My landlord won't fix the leaky roof. What can I do?"
user_query3 = "What is the procedure for eviction?"

response1 = generate_response(user_query1, legal_qa)
response2 = generate_response(user_query2, legal_qa)
response3 = generate_response(user_query3, legal_qa)

print(f"User Query: {user_query1}\nLawBot: {response1}\n")
print(f"User Query: {user_query2}\nLawBot: {response2}\n")
print(f"User Query: {user_query3}\nLawBot: {response3}\n")