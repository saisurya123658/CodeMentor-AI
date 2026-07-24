from utils.llm import MentorAI

agent = MentorAI()

question = input("Ask: ")

answer = agent.ask(question)

print("\nAnswer:\n")

print(answer)