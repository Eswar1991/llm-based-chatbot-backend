def build_messages(user_message: str, sources: list):
    system_message = (
        "You are a helpful AI chatbot. "
        "Answer clearly and briefly. "
        "If web search results are provided, use them as grounding context. "
        "If the answer is uncertain, say so honestly."
    )

    if not sources:
        return [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message}
        ]

    context_lines = []
    for idx, src in enumerate(sources, start=1):
        context_lines.append(
            f"Source {idx}:\nTitle: {src['title']}\nURL: {src['url']}\nSnippet: {src['content']}"
        )

    context_block = "\n\n".join(context_lines)

    user_block = (
        f"User question:\n{user_message}\n\n"
        f"Web search context:\n{context_block}\n\n"
        "Use the web search context if relevant. Mention source numbers in plain text if needed."
    )

    return [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_block}
    ]