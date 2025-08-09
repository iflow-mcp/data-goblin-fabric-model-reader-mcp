# DXT Build Instructions

## Overview
DXT files are ZIP archives containing an MCP server package for one-click installation.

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

## Build Process

Run the builder script:
```bash
python build_dxt.py
```

This will:
1. Create `manifest.json` with server metadata
2. Copy all source files to `server/` subdirectory
3. Include documentation and dependencies
4. Create ZIP archive as `fabric-model-reader.dxt`

## Key Points
- DXT files are ZIP archives, not JSON configuration files
- Single DXT package works across platforms with `python` command
- All tools and documentation are included automatically
- Output goes to `releases/` directory