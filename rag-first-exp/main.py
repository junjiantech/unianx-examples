import chunk
import embed

def get_prompt(question) -> str:
    chunks = embed.query_db(question)
    
    prompt = "Please answer user's question according to content\n"
    prompt += f"Question: {question}\n"
    prompt += f"Context: \n"
    for c in chunks:
        prompt += f"{c}\n"
        prompt += "----------------\n"
    
    return prompt

if __name__ == '__main__': 
    print(f"begin running {__file__}")
    question = "令狐冲痛了嘛？"
    print(f"question: {question}\n")
    prompt = get_prompt(question)
    print(f"Ask:\n{embed.chat_response(prompt=prompt)}")
    
    