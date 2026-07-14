def build_prompt(persona, history):
    prompt = persona + "\n\n"

    for message in history:
        role = message["role"]
        content = message["content"]

        if role == "user":
            prompt += f"User: {content}\n"
        else:
            prompt += f"Assistant: {content}\n"

    prompt += "\nAssistant:"

    return prompt