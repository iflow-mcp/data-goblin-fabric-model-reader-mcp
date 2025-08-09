#!/usr/bin/env python3

import json
import tempfile
import zipfile
from pathlib import Path
import shutil

class DXTBuilder:
    def __init__(self):
        self.project_root = Path.cwd()
        self.releases_dir = self.project_root / "releases"
        self.releases_dir.mkdir(exist_ok=True)
        
    def build_dxt(self, output_name: str, command: str = "python") -> Path:
        """Build a DXT package file"""
        output_path = self.releases_dir / output_name
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Create manifest.json
            manifest = {
                "schemaVersion": 1,
                "name": "fabric-model-reader-mcp",
                "version": "1.0.0",
                "description": "MCP server for Microsoft Fabric semantic model operations",
                "runtime": {
                    "command": command,
                    "args": ["server.py"]
                },
                "outputFormat": "text"
            }
            
            with open(temp_path / "manifest.json", "w") as f:
                json.dump(manifest, f, indent=2)
            
            # Create server directory and copy source files
            server_dir = temp_path / "server"
            server_dir.mkdir()
            
            # Copy main server file
            src_server = self.project_root / "server" / "fabric-model-reader-mcp.py"
            if src_server.exists():
                shutil.copy2(src_server, server_dir / "server.py")
            
            # Copy requirements.txt
            req_file = self.project_root / "server" / "requirements.txt"
            if req_file.exists():
                shutil.copy2(req_file, temp_path / "requirements.txt")
            
            # Copy LICENSE
            license_file = self.project_root / "LICENSE"
            if license_file.exists():
                shutil.copy2(license_file, temp_path / "LICENSE")
            
            # Copy README.md
            readme_file = self.project_root / "README.md"
            if readme_file.exists():
                shutil.copy2(readme_file, temp_path / "README.md")
            
            # Copy icon.png if it exists
            icon_file = self.project_root / "icon.png"
            if icon_file.exists():
                shutil.copy2(icon_file, temp_path / "icon.png")
            
            # Copy build instructions
            build_dir = self.project_root / "build"
            if build_dir.exists():
                dest_build_dir = temp_path / "build"
                shutil.copytree(build_dir, dest_build_dir)
            
            # Create ZIP archive
            with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for file_path in temp_path.rglob('*'):
                    if file_path.is_file():
                        arcname = file_path.relative_to(temp_path)
                        zf.write(file_path, arcname)
        
        return output_path

def main():
    builder = DXTBuilder()
    
    # Build single DXT package
    output_path = builder.build_dxt("fabric-model-reader.dxt", "python")
    size_kb = output_path.stat().st_size / 1024
    print(f"Created {output_path.name} ({size_kb:.1f} KB)")

if __name__ == "__main__":
    main()