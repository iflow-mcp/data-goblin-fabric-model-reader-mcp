# Fabric Model Reader MCP

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://github.com/anthropics/mcp)
[![DXT](https://img.shields.io/badge/DXT-Compatible-orange.svg)](https://github.com/anthropics/dxt)
[![License](https://img.shields.io/badge/license-Non--Commercial-red.svg)](LICENSE)

Basic single-file MCP server for reading and analyzing Fabric semantic models. Available as both a standalone MCP server and a Desktop Extension (DXT).

**⚠️ IMPORTANT: This extension requires authentication with Microsoft/Azure to access Power BI workspaces. You must authenticate using Azure CLI or provide a Personal Access Token before use.**

## Quick Start

### For Claude Desktop Users (Easiest)

**Prerequisites**: 
1. Python 3.8+ must be installed and in your PATH
   - **Mac/Linux**: Usually pre-installed as `python3`. Use the `_python3` version.
   - **Windows**: Download from [python.org](https://python.org) - during installation, check "Add Python to PATH". Use the `_python` version.

2. Install required Python packages:
   ```bash
   # For Mac/Linux:
   pip3 install fastmcp requests keyring
   
   # For Windows:
   pip install fastmcp requests keyring
   ```

**Installation**:
1. Download `fabric-model-reader_python3.dxt` or `fabric-model-reader_python.dxt` (check the repository for the latest .dxt file)
2. Double-click the `.dxt` file
3. Click "Install" in Claude Desktop
4. **Configure authentication** (see Authentication section below)

### For Other MCP Clients

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your MCP client to use this server. Example for VS Code:
```json
{
  "mcpServers": {
    "fabric-model-reader": {
      "command": "python3",
      "args": ["path/to/fabric-model-reader-mcp.py"]
    }
  }
}
```

3. Authenticate using one of the supported methods:
- Personal Access Token
- Azure CLI

4. Start using the server through your MCP client.

5. For convenient use, you should use the [Fabric Workspace Reader MCP server](https://github.com/data-goblin/fabric-workspace-reader-mcp) and other supported Microsoft Fabric MCP servers.

### Authentication
The extension supports three authentication methods:
- **Azure CLI**: `az login` (recommended)
- **Environment Variable**: Set `POWERBI_TOKEN`
- **System Keyring**: Store token securely in system keyring

## Available Tools

### get_model_definition
Get the TMDL definition of a semantic model with pagination and filtering support.

**Parameters:**
- `workspace_id` (required): The workspace ID
- `dataset_id` (required): The dataset/semantic model ID
- `file_filter` (optional): Filter for specific files (e.g., 'measures', 'tables/', 'relationships.tmdl')
- `page` (optional): Page number for pagination. Use either page or file_range, not both.
- `page_size` (optional, default: 10): Number of files per page
- `metadata_only` (optional, default: false): If true, returns only file paths without content
- `file_range` (optional): File range to retrieve (e.g., '1-10', '11-20'). Use either page or file_range, not both.

**Example usage:**
```
# Get files 1-10 using file range (recommended for complete retrieval)
get_model_definition(workspace_id="...", dataset_id="...", file_range="1-10")

# Get files 11-20
get_model_definition(workspace_id="...", dataset_id="...", file_range="11-20")

# Get first page of model definition
get_model_definition(workspace_id="...", dataset_id="...")

# Get only measures with file range
get_model_definition(workspace_id="...", dataset_id="...", file_filter="measure", file_range="1-5")

# View all available files without content
get_model_definition(workspace_id="...", dataset_id="...", metadata_only=true)

# Navigate to specific page
get_model_definition(workspace_id="...", dataset_id="...", page=2, page_size=15)
```

### execute_dax_query
Execute a DAX query against a Power BI dataset.

**Parameters:**
- `workspace_id` (required): The workspace ID
- `dataset_id` (required): The dataset/semantic model ID
- `query` (required): The DAX query to execute

**Example usage:**
```
execute_dax_query(
    workspace_id="...", 
    dataset_id="...", 
    query="EVALUATE SUMMARIZECOLUMNS('Product'[Category], \"@TotalSales\", SUM('Sales'[Amount]))"
)
```

## AI References
Code and docs were created with the help of the following AI models:
- Claude Opus 4.0
- Claude Sonnet 4.0
- Gemini 2.5


## Security & Privacy Disclaimer

**IMPORTANT**: Users of this software are **solely responsible** for:
- 🔐 **Securing authentication credentials** and access tokens
- 🏢 **Compliance** with organizational data security policies
- 🛡️ **Protecting sensitive data** accessed through this software
- 📋 **Regulatory compliance** with GDPR, CCPA, and other data privacy laws
- 🚨 **Implementing access controls** and proper data handling procedures

The authors assume **NO responsibility** for:
- Data breaches or unauthorized access
- Privacy violations or data exposure
- Misuse of organizational data
- Security incidents resulting from use of this software

## General Disclaimer

THIS SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. THE USER ASSUMES ALL RESPONSIBILITY AND RISK FOR THE USE OF THIS SOFTWARE.
