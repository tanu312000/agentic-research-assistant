from crewai import Agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class QueryRouter:
    def __init__(self):
        llm = ChatGroq(model="llama-3.1-8b-instant")
        self.agent = Agent(
            role="router",
            goal="Select the correct information source.",
            backstory = "You classify queries to decide between vectorstore or websearch.",
            verbose = False,
            llm=llm
        )

    def route(self, query:str):
        q=query.lower()
        if "explain" in q or "in the paper" in q or "attention" in q or "transformer" in q:
            return "vectorstore"
        return "web"


# if __name__ == "__main__":
    # router=QueryRouter()
    # print("Type Your Question")
    # user_query = input("Explain")
    #
    # decision = router.route(user_query)
    # print("Router Decision")
    # print("=====================")
    # print(f" {decision.upper()} selected")