# Fabric Model Reader Desktop Extensions (DXT)

This folder contains Desktop Extension (.dxt) files for the Fabric Model Reader MCP server. These extensions provide one-click installation for Claude Desktop, eliminating the need for manual dependency management.

## Available Extensions

### 🐍 fabric-model-reader.dxt
**Default Python Extension**
- Uses the system's default `python` command
- Recommended for most users
- Works with Python environments where `python` points to Python 3.x

### 🐍 fabric-model-reader_python.dxt  
**Explicit Python Extension**
- Uses the explicit `python` command
- Identical functionality to the default version
- Useful if you need to explicitly specify the python command

### 🐍 fabric-model-reader_python3.dxt
**Python3 Extension**
- Uses the `python3` command specifically
- Recommended for systems where Python 2 and 3 coexist
- Ensures Python 3.x is used regardless of system defaults

## Installation Instructions

1. **Download**: Choose and download the appropriate `.dxt` file for your system
2. **Install**: Double-click the `.dxt` file to install in Claude Desktop
3. **Configure**: (Optional) Set your Power BI token in the extension settings

## Which Extension Should I Use?

| Scenario | Recommended Extension |
|----------|----------------------|
| Windows with Python from Microsoft Store | `fabric-model-reader.dxt` |
| Windows with Anaconda/Miniconda | `fabric-model-reader.dxt` |
| macOS with Homebrew Python | `fabric-model-reader_python3.dxt` |
| Linux with system Python | `fabric-model-reader_python3.dxt` |
| Systems with both Python 2 & 3 | `fabric-model-reader_python3.dxt` |
| Unsure about your setup | `fabric-model-reader.dxt` (try first) |

## Authentication Options

The extension supports three authentication methods (tried in order):

1. **Environment Variable**: Set `POWERBI_TOKEN` environment variable
2. **Azure CLI**: Run `az login` to authenticate (recommended)  
3. **System Keyring**: Store token with `keyring set powerbi token`

## Tools Provided

Once installed, the extension provides these MCP tools:

- **get_model_definition**: Retrieve complete TMDL definitions of semantic models
- **execute_dax_query**: Execute DAX queries against Power BI datasets

## Requirements

- Claude Desktop (latest version)
- Python 3.8 or later
- Required Python packages (automatically bundled):
  - `requests`
  - `keyring`  
  - `fastmcp`

## Troubleshooting

### Extension Won't Install
- Ensure Claude Desktop is up to date
- Check that you have administrator privileges
- Try a different extension variant

### Authentication Issues
1. Try `az login` first (easiest method)
2. Verify your token has appropriate Power BI permissions
3. Check environment variables are set correctly

### Python Command Not Found
- If `fabric-model-reader.dxt` fails, try `fabric-model-reader_python3.dxt`
- Ensure Python is installed and in your PATH
- Check Python version with `python --version` or `python3 --version`

## Support

For issues and support:
- GitHub Issues: [fabric-model-reader-mcp/issues](https://github.com/data-goblin/fabric-model-reader-mcp/issues)
- Repository: [fabric-model-reader-mcp](https://github.com/data-goblin/fabric-model-reader-mcp)

## Version Information

- **Extension Version**: 1.0.0
- **DXT Format**: 0.1
- **Minimum Claude Version**: 3.5
- **Supported Platforms**: Windows, macOS, Linux