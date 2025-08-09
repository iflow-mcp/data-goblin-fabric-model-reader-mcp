# Fabric Model Reader MCP Desktop Extensions (DXT)

Desktop Extension (.dxt) files for one-click installation in Claude Desktop.

## Available Extensions

- **fabric-model-reader.dxt** - Default Python extension
- **fabric-model-reader_python.dxt** - Explicit Python command  
- **fabric-model-reader_python3.dxt** - Python 3 specific

## Installation

1. Download the appropriate .dxt file
2. Double-click to install in Claude Desktop
3. Configure authentication (Azure CLI or Personal Access Token)

## Authentication Options

Choose one method:
- **Azure CLI**: Run `az login` (recommended)
- **Environment Variable**: Set `POWERBI_TOKEN`
- **System Keyring**: Store token securely

## Tools Available

- **get_model_definition** - Retrieve TMDL definitions with pagination
- **execute_dax_query** - Execute DAX queries against datasets

## Documentation

- [DXT Format Documentation](https://docs.anthropic.com/en/docs/mcp/desktop-extensions)
- [Repository](https://github.com/data-goblin/fabric-model-reader-mcp)