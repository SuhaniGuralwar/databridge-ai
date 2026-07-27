from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI

def get_sql_chain(openai_api_key: str):
    # Connect to local SQLite database engine
    db = SQLDatabase.from_uri("sqlite:///enterprise_sales.db")
    
    # Initialize OpenAI LLM Model
    llm = ChatOpenAI(
        model="gpt-3.5-turbo", 
        temperature=0, 
        openai_api_key=openai_api_key
    )
    
    # Create the SQL Agent Executor
    agent_executor = create_sql_agent(
        llm=llm,
        db=db,
        verbose=True,
        agent_type="openai-tools"
    )
    return agent_executor