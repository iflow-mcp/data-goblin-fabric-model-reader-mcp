# Fabric Model Reader MCP - Build Instructions

## Overview

This document describes how to build the DXT (Desktop Extension) package for the Fabric Model Reader MCP server. DXT files are ZIP archives containing an MCP server package for one-click installation in Claude Desktop.

## Structure
```
.dxt (ZIP archive)
├── manifest.json       # Server metadata and configuration
├── server/            # Python source files
├── requirements.txt   # Dependencies
├── LICENSE           # License file
├── README.md         # Documentation
├── icon.png          # Server icon
└── build/            # Build documentation
```

## Prerequisites

- Python 3.8 or higher
- All required dependencies installed (`pip install -r requirements.txt`)
- Valid project structure with source files

## Build Process

### Step 1: Prepare Environment

Ensure you have the necessary build tools:
```bash
# Install build dependencies if needed
pip install -r requirements.txt
```

### Step 2: Run Build Script

Execute the builder script from the project root:
```bash
python build_dxt.py
```

### Step 3: Verify Output

The build process will:
1. Create `manifest.json` with server metadata and configuration
2. Copy all source files to `server/` subdirectory
3. Include documentation, dependencies, and license files
4. Create ZIP archive as `fabric-model-reader.dxt`
5. Output the final DXT file to `releases/` directory

## Key Points

- **Format**: DXT files are ZIP archives, not JSON configuration files
- **Compatibility**: Single DXT package works across platforms using standard `python` command
- **Completeness**: All tools, documentation, and dependencies are included automatically
- **Output Location**: Final DXT package is created in the `releases/` directory
- **Installation**: Users can double-click the DXT file to install in Claude Desktop

## Testing the Build

After building:
1. Locate the DXT file in the `releases/` directory
2. Test installation by double-clicking the DXT file
3. Verify the server appears in Claude Desktop MCP server list
4. Test basic functionality with sample workspace queries

## Troubleshooting Build Issues

**Build script fails:**
- Verify Python 3.8+ is installed
- Check that all required source files exist
- Ensure write permissions to the `releases/` directory

**DXT file won't install:**
- Verify the ZIP structure matches the expected format
- Check that `manifest.json` contains valid configuration
- Ensure all dependencies are listed in `requirements.txt`

**Server doesn't start after installation:**
- Verify authentication requirements are met
- Check that Python dependencies are available
- Review Claude Desktop logs for error messages