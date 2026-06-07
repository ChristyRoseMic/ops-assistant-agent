import asyncio
import pathlib
import os
import google.auth
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google.genai import types
from fastapi.middleware.cors import CORSMiddleware
from google.adk.agents.llm_agent import Agent
from google.adk.tools.bigquery import BigQueryCredentialsConfig, BigQueryToolset
from google.adk.tools.skill_toolset import SkillToolset
from google.adk.skills import load_skill_from_dir
from google.adk.tools.load_memory_tool import LoadMemoryTool
from google.adk.tools.preload_memory_tool import  PreloadMemoryTool
from google.adk.agents.callback_context import CallbackContext
from google.adk.runners import Runner

# Native ADK Cloud-Backed Services
from google.adk.memory import VertexAiMemoryBankService
from google.adk.sessions import VertexAiSessionService

# 1. Environment Setup
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "zoom-shops-dev.json"
PROJECT_ID = "zoom-shops-dev"
LOCATION = "us-central1" 
AGENT_ENGINE_ID = "4783397299092979712"

# Initialize FastAPI App
app = FastAPI(title="Ops Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows your local React server (or Zoom) to connect
    allow_credentials=True,
    allow_methods=["*"],  # Allows POST, GET, OPTIONS, etc.
    allow_headers=["*"],  # Allows Content-Type and custom auth headers
)

# Define the structure of the incoming HTTP request
class ChatRequest(BaseModel):
    message: str
    session_id: str = "user-123"
    user_id: str = "user-123"

# 2. Setup your Memory Generation Callback
async def generate_memories_callback(callback_context: CallbackContext):
    recent_events = callback_context.session.events[-5:]
    if recent_events:
        await callback_context.add_events_to_memory(events=recent_events)
    
memory_retrieval_tools = [PreloadMemoryTool()]

# BigQuery Credentials & Toolset Setup
creds, _ = google.auth.load_credentials_from_file("zoom-shops-dev.json")
credentials_config = BigQueryCredentialsConfig(credentials=creds)

bigquery_toolset = BigQueryToolset(
    credentials_config=credentials_config,   
    tool_filter=[
        'list_dataset_ids',
        'get_dataset_info',
        'list_table_ids',
        'get_table_info',
        'execute_sql',
    ]
)

skill_path_sales = pathlib.Path(__file__).parent / "skills" / "sales-routing"
sales_skill = load_skill_from_dir(skill_path_sales)
sales_toolset = SkillToolset(skills=[sales_skill])
skill_path_transfer = pathlib.Path(__file__).parent / "skills" / "transfer-data-routing"
transfer_data_skill = load_skill_from_dir(skill_path_transfer)
combined_skill_toolset = SkillToolset(skills=[sales_skill,transfer_data_skill])

root_agent = Agent(
    model="gemini-2.5-pro",
    name="bigquery_agent",
    description="You are a helpful operations assistant.",
    instruction='''You can analyse data with access to several BigQuery tools. 
    Make use of those tools to answer the user's questions.
    Always consider the project id to zoom-shops-dev''',
    tools=[bigquery_toolset,combined_skill_toolset, *memory_retrieval_tools],
    after_agent_callback=generate_memories_callback,
)   

# 3. Instantiate Persistent Cloud Services directly through the ADK
session_service = VertexAiSessionService(
    project=PROJECT_ID,
    location=LOCATION,
    agent_engine_id=AGENT_ENGINE_ID
)

memory_service = VertexAiMemoryBankService(
    project=PROJECT_ID,
    location=LOCATION,
    agent_engine_id=AGENT_ENGINE_ID
)

# Connect everything to the persistent Runner
runner = Runner(
    agent=root_agent,
    app_name="bigquery_app",
    session_service=session_service,
    memory_service=memory_service  
)

# --- FastAPI API Endpoints ---

@app.get("/")
def health_check():
    """Simple health check endpoint so Cloud Run (and you) knows it's alive."""
    return {"status": "healthy", "agent": "bigquery_agent"}

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """The main endpoint your agent will use to communicate."""
    try:
        # 1. Fetch or create a structurally valid Session object instance
        if not request.session_id or request.session_id == "user-123":
            # Turn 1: Create an officially managed cloud session resource mapping
            gcp_session = await session_service.create_session(
                app_name="bigquery_app",
                user_id=request.user_id
            )
        else:
            try:
                # Turn 2+: Hydrate the existing session resource representation back out of Vertex AI
                gcp_session = await session_service.get_session(
                    app_name="bigquery_app",
                    user_id=request.user_id,
                    session_id=request.session_id
                )
            except Exception:
                # Fallback safety: If an unexpected session drop occurs, generate a new one
                gcp_session = await session_service.create_session(
                    app_name="bigquery_app",
                    user_id=request.user_id
                )

        # 2. Build the structured message payload
        structured_message = types.Content(
            role="user", 
            parts=[types.Part.from_text(text=request.message)]
        )
        
        # 3. CRITICAL ADK FIX: Pass gcp_session.id explicitly, ensuring 
        # the user_id aligns with the session instantiation configurations.
        event_stream = runner.run_async(
            new_message=structured_message,
            session_id=gcp_session.id,  
            user_id=request.user_id 
        )
        
        final_text = ""
        async for event in event_stream:
            if event.is_final_response():
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            final_text = part.text
                break
                
        if not final_text:
            return {"response": "The agent processed the request but returned an empty stream."}
            
        # Return the verified string ID property back out to your React app
        return {
            "response": final_text,
            "session_id": gcp_session.id
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Cloud Run automatically injects the PORT environment variable. 
    # If not present locally, it defaults to 8080.
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("agent:app", host="0.0.0.0", port=port)