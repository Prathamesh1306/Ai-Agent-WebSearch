# from langchain_groq import ChatGroq
# from langchain.memory import ConversationBufferMemory, ConversationBufferWindowMemory
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv
# import os
# from Promtps.general_prompt import system_prompt 
# load_dotenv()

# groq_key=os.getenv("Groq_api")

# # memory= ConversationBufferMemory(memory_key="chat_history", return_messages=True)
# memory= ConversationBufferWindowMemory(memory_key="chat_history", return_messages=True, k=4)

# prompt = ChatPromptTemplate.from_messages([
#   ("system",system_prompt),
#   ("placeholder","{chat_history}"),
#   ("user","{query}")
# ])


# llm=ChatGroq(
#     api_key=groq_key,
#     model="openai/gpt-oss-120b"
# )


# ###### MANUAL LLM calling
# # def llm_call(query):
    
# #     messages=[{"role":"system", "content":system_prompt}]

# #     messages.extend(memory.load_memory_variables({})["chat_history"])

# #     messages.append({"role":"user", "content":query})
    
# #     response= llm.invoke(messages)
    
# #     memory.save_context({"input":query},{"output":response.content})
# #     return response.content


# ##### LECL pipline
# def llm_call(query):
#     chain = prompt | llm
    
#     chat_history = memory.load_memory_variables({})["chat_history"]
    
#     response = chain.invoke(
#         {"query":query, "chat_history":chat_history}
#     ).content

#     memory.save_context(
#         {"input":query},
#         {"output":response}
#         )

#     return response


# query=""
# while query.lower()!="exit":
#     query=input("Enter you message: ")
#     print(llm_call(query))


# #////////////////////////////////////////////////////////              Runnablee Ai agent building      ////////////////

# from langchain_groq import ChatGroq
# from langchain.memory import ConversationBufferWindowMemory
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.prompts.chat import MessagesPlaceholder
# from langchain_core.runnables import RunnableWithMessageHistory
# from Promtps.general_prompt import system_prompt

# from dotenv import load_dotenv
# import os
# load_dotenv()

# llm = ChatGroq(
#     api_key=os.getenv("Groq_api"),
#     model="openai/gpt-oss-120b"
#     )

# memory = ConversationBufferWindowMemory(memory_key="chat_history" , return_messages=True, k=3)

# prompt = ChatPromptTemplate.from_messages([
#     ("system",system_prompt),
#     MessagesPlaceholder(variable_name="chat_history"),
#     ("user","{query}")
# ])

# chat_chain = RunnableWithMessageHistory (
#     chain = prompt | llm,
#     memory = memory
# )

# def chat_bot(query):
#     response = chat_chain.invoke(
#         {"query":query}
#         ).content
    
#     return response

# q=""
# while q!="exit":
#     q=input("Enter meesage: ")
#     print(chat_bot(q))
    












########///////////////////////////////////////////////       Ai - Agent with real time

from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferWindowMemory
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from functools import partial

from Promtps.general_prompt import system_prompt
from Tools.web_search_serp import serpapi_search
from dotenv import load_dotenv
import os

load_dotenv()

Serp_api=os.getenv("Serp_api")

llm=ChatGroq(
    api_key=os.getenv("Groq_api"),
    model="openai/gpt-oss-120b"
)

memory = ConversationBufferWindowMemory(memory_key="chat_history", return_messages=True, k=5)

tools=[
    Tool(
        name="Websearch",
        func=partial(serpapi_search, api_key=Serp_api),
        description="This tools is used search on web by serp google engine"
    )
]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    memory=memory,
    agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    agent_kwargs={
    "system_message": system_prompt
},
    # verbose=True
)


q=""
while q!="exit":
    q=input("Enter message: ")
    response = agent.invoke({"input": q})
    print(response["output"])