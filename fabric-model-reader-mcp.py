"""
fabric-model-reader.py
================================
Minimal Power BI MCP Server for querying and discovery (FastMCP)

Example prompts to test this server:
'How many measures are in the semantic model Y?'
'What is the DAX for measure Z?'
'What is the total sales by product category?'
"""


#region Imports
import json
import requests
import os
import time
import base64
import keyring
from fastmcp import FastMCP
#endregion


#region Configuration
# Create server
mcp = FastMCP("powerbi-server")

# API endpoint constants
POWERBI_API = "https://api.powerbi.com/v1.0/myorg"
FABRIC_API = "https://api.fabric.microsoft.com/v1"
#endregion


#region Helper Functions
# Authentication function
def get_access_token():
    """Get access token in 1 of 3 different methods."""
    # 1. First try to get token from environment variable
    #    Store token in mcp.json securely as a password
    #    or set it in your environment: export POWERBI_TOKEN
    token = os.environ.get("POWERBI_TOKEN", "")
    if token:
        return token

    # 2. Try Azure CLI
    #    Run `az login` to authenticate first
    try:
        import subprocess
        result = subprocess.run(
            ["az", "account", "get-access-token", "--resource", "https://analysis.windows.net/powerbi/api"],
            capture_output=True, text=True, check=True
        )
        return json.loads(result.stdout)["accessToken"]
    except:
        pass

    # 3. Try keyring as fallback
    #    Run `keyring set powerbi token` to store your token securely
    try:
        return keyring.get_password("powerbi", "token") or ""
    except:
        return ""

# Get token
TOKEN = get_access_token()

# Create session with default headers
session = requests.Session()
session.headers.update({
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
})


# Function to make API requests with error handling
def make_request(url, method="GET", data=None):
    """
    Makes an HTTP request to the specified URL.
    Supports GET and POST methods with JSON data.
    Returns JSON response or error message.
    """
    try:
        response = session.request(method, url, json=data)
        return response.json() if response.ok else {"error": f"HTTP {response.status_code}: {response.text[:200]}"}
    except Exception as e:
        return {"error": str(e)}


# Function for LRO (Long Running Operation) handling
def wait_for_operation(location_url, retry_seconds=30):
    """
    Waits for a long-running operation to complete.
    Polls the provided location URL until the operation is done.
    Returns the final result or an error message.
    """
    while True:
        time.sleep(retry_seconds)
        response = session.get(location_url)
        
        if not response.ok:
            return {"error": f"Failed to check status: {response.status_code}"}
        
        data = response.json()
        status = data.get('status', '')
        
        if status == 'Succeeded':
            result_response = session.get(f"{location_url}/result")
            return result_response.json() if result_response.ok else {"error": "Failed to get result"}
        elif status == 'Failed':
            return {"error": data.get('error', 'Operation failed')}
#endregion


#region MCP Tools
@mcp.tool()
def get_model_definition(workspace_id: str, dataset_id: str) -> str:
    """
    Get the complete TMDL definition of a semantic model including tables, columns, measures, and relationships.
    Returns full model structure in TMDL format which is necessary to do before evaluating DAX queries.
    Examples: 'show me the data model', 'what tables are in this dataset?', 'get all measures and their DAX'
    """
    url = f"{FABRIC_API}/workspaces/{workspace_id}/semanticModels/{dataset_id}/getDefinition"
    response = session.post(url)
    
    if response.status_code == 202:
        result = wait_for_operation(response.headers.get('Location'), 
                                  int(response.headers.get('Retry-After', 30)))
    elif response.ok:
        result = response.json()
    else:
        return f"Error: HTTP {response.status_code}"
    
    if "error" in result:
        return f"Error: {result['error']}"
    
    # Extract and decode TMDL parts
    parts = result.get("definition", {}).get("parts", [])
    if not parts:
        return "No model definition found"
    
    output = [f"Dataset Model Definition (TMDL Format)\n{'='*40}\n"]
    
    for part in (p for p in parts if p.get("path", "").endswith('.tmdl')):
        try:
            content = base64.b64decode(part.get("payload", "")).decode('utf-8')
            output.extend([
                f"\n{'─'*40}\n",
                f"File: {part['path']}\n",
                f"{'─'*40}\n",
                content,
                "\n"
            ])
        except Exception as e:
            output.append(f"\nError decoding {part.get('path', 'unknown')}: {str(e)}\n")
    
    return ''.join(output)


@mcp.tool()
def execute_dax_query(workspace_id: str, dataset_id: str, query: str) -> str:
    """
    Execute a DAX query against a Power BI dataset.
    Returns query results as JSON data.
    Examples:
        'tell me the total sales by product category',
        'what is the revenue and profit by year and month?',
        'how many customers are there by country?'
    Example DAX queries:
        "EVALUATE SUMMARIZECOLUMNS('Product'[Category], "@TotalSales", SUM('Sales'[Amount]))", 
        "EVALUATE SUMMARIZECOLUMNS('Date'[Year], 'Date'[Month], "@Revenue", SUM('Sales'[Revenue]), "@Profit", SUM('Sales'[Profit]))", 
        "EVALUATE SUMMARIZECOLUMNS('Customer'[Country], "@CustomerCount", COUNTROWS('Customer'))"
    """
    url = f"{POWERBI_API}/groups/{workspace_id}/datasets/{dataset_id}/executeQueries"
    result = make_request(url, method="POST", data={"queries": [{"query": query}]})
    
    if "error" in result:
        return f"Error: {result['error']}"
    
    # Return the actual data
    results = result.get("results", [])
    return json.dumps(results[0]["tables"], indent=2) if results and "tables" in results[0] else "No data returned"
#endregion


#region Main Entry Point
if __name__ == "__main__":
    mcp.run()
#endregion