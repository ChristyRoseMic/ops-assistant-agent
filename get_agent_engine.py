import os
import google.auth
import vertexai

# 1. Point environment variables to your credential file
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "zoom-shops-dev.json"
PROJECT_ID = "zoom-shops-dev"
LOCATION = "us-central1"

# 2. Authenticate and initialize the Vertex AI Next-Gen client
credentials, _ = google.auth.load_credentials_from_file("zoom-shops-dev.json")
vertexai.init(project=PROJECT_ID, location=LOCATION, credentials=credentials)

# 3. Connect using the managed client orchestration API
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

print("Creating your Vertex AI Agent Engine Instance (this may take up to a minute)...")
try:
    # This automatically instantiates a managed backend context for your memory bank
    agent_engine = client.agent_engines.create()
    
    # Extract the resource path or numerical suffix string
    full_resource_name = agent_engine.api_resource.name
    engine_id = full_resource_name.split("/")[-1]
    
    print("\n==============================================")
    print(f"SUCCESS! Your AGENT_ENGINE_ID is: {engine_id}")
    print("==============================================")
    print(f"Full Resource URI: {full_resource_name}")
    
except Exception as e:
    print(f"Failed to create instance: {e}")