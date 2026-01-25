from langchain_classic.memory import ConversationBufferMemory

def build_memory(max_turns: int):
    return ConversationBufferMemory(
        k=max_turns,
        return_messages=True,
    )
