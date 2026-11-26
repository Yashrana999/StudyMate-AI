from agents.ai_provider import AIProvider

provider = AIProvider()

print("Available providers:", provider.available_providers())

# Test Groq
try:
    llm = provider.get_llm("groq")

    response = llm.invoke("Say hello in one sentence.")

    print("\nGroq Response:")
    print(response.content)

except Exception as e:
    print("\nGroq Error:", e)


# Test OpenRouter
try:
    llm = provider.get_llm("openrouter")

    response = llm.invoke("Say hello in one sentence.")

    print("\nOpenRouter Response:")
    print(response.content)

except Exception as e:
    print("\nOpenRouter Error:", e)