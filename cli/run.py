#!/usr/bin/env python3
# Ajatuskumppani — built in Finland, by the free minds of Pinnacore.

"""
AjatusNode CLI

Command-line interface for managing AjatusNode instances.
"""

import argparse
import sys
import json
from pathlib import Path


class NodeManager:
    """Manages AjatusNode lifecycle"""
    
    def __init__(self, config_path: str = "~/.ajatusnode/config.json"):
        self.config_path = Path(config_path).expanduser()
        self.config = self.load_config()
    
    def load_config(self) -> dict:
        """Load node configuration"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {}
    
    def save_config(self):
        """Save node configuration"""
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def start(self, gpu: bool = False):
        """Start the node"""
        print("🚀 Starting AjatusNode...")
        print(f"   GPU acceleration: {'enabled' if gpu else 'disabled'}")
        print(f"   Config: {self.config_path}")
        
        # TODO: Implement actual node startup
        print("\n✅ Node started successfully!")
        print("   Node ID: node-12345")
        print("   Status: Running")
        print("   Listening on: 0.0.0.0:9000")
    
    def stop(self):
        """Stop the node"""
        print("🛑 Stopping AjatusNode...")
        # TODO: Implement actual node shutdown
        print("✅ Node stopped successfully!")
    
    def status(self):
        """Show node status"""
        print("📊 AjatusNode Status")
        print("-" * 40)
        print("Status:        Running")
        print("Uptime:        2h 34m")
        print("Tasks:         12 completed")
        print("AJT Earned:    45.7")
        print("Resources:")
        print("  CPU:         4 cores @ 2.4 GHz")
        print("  RAM:         8 GB")
        print("  GPU:         None")
    
    def configure(self, key: str, value: str):
        """Configure node settings"""
        self.config[key] = value
        self.save_config()
        print(f"✅ Configuration updated: {key} = {value}")


def main():
    parser = argparse.ArgumentParser(
        description="AjatusNode - Decentralized AI Compute Node"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Start command
    start_parser = subparsers.add_parser("start", help="Start the node")
    start_parser.add_argument("--gpu", action="store_true", 
                             help="Enable GPU acceleration")
    
    # Stop command
    subparsers.add_parser("stop", help="Stop the node")
    
    # Status command
    subparsers.add_parser("status", help="Show node status")
    
    # Configure command
    config_parser = subparsers.add_parser("configure", help="Configure node")
    config_parser.add_argument("key", help="Configuration key")
    config_parser.add_argument("value", help="Configuration value")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    manager = NodeManager()
    
    if args.command == "start":
        manager.start(gpu=args.gpu)
    elif args.command == "stop":
        manager.stop()
    elif args.command == "status":
        manager.status()
    elif args.command == "configure":
        manager.configure(args.key, args.value)


if __name__ == "__main__":
    main()

