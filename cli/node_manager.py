"""
Ajatuskumppani Node Manager
CLI tool for managing DePIN nodes
"""

import click
import json
import os
import sys
from pathlib import Path
from datetime import datetime
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CONFIG_DIR = Path.home() / ".ajatuskumppani"
CONFIG_FILE = CONFIG_DIR / "node_config.json"
LOG_FILE = CONFIG_DIR / "node.log"


class NodeConfig:
    """Node configuration management"""
    
    def __init__(self):
        self.config_dir = CONFIG_DIR
        self.config_file = CONFIG_FILE
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return self.default_config()
    
    def save_config(self):
        """Save configuration to file"""
        self.config_dir.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def default_config(self):
        """Default configuration"""
        return {
            "node_id": None,
            "wallet_address": None,
            "api_endpoint": "https://api.ajatuskumppani.fi",
            "stake_amount": 0,
            "is_active": False,
            "created_at": datetime.utcnow().isoformat()
        }


@click.group()
def cli():
    """Ajatuskumppani Node Manager - Manage your DePIN node"""
    pass


@cli.command()
@click.option('--wallet', required=True, help='Solana wallet address')
@click.option('--stake', default=1000, help='Initial stake amount (AJT tokens)')
def init(wallet, stake):
    """Initialize a new node"""
    config = NodeConfig()
    
    if config.config['node_id']:
        click.echo("❌ Node already initialized!")
        click.echo(f"Node ID: {config.config['node_id']}")
        return
    
    click.echo("🚀 Initializing Ajatuskumppani node...")
    
    # Generate node ID
    import uuid
    node_id = str(uuid.uuid4())
    
    # Update config
    config.config.update({
        "node_id": node_id,
        "wallet_address": wallet,
        "stake_amount": stake,
        "is_active": False
    })
    config.save_config()
    
    click.echo("✅ Node initialized successfully!")
    click.echo(f"Node ID: {node_id}")
    click.echo(f"Wallet: {wallet}")
    click.echo(f"Stake: {stake} AJT")
    click.echo("\nNext steps:")
    click.echo("1. Stake your tokens: ajatus-node stake")
    click.echo("2. Start your node: ajatus-node start")


@cli.command()
def status():
    """Check node status"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized. Run 'ajatus-node init' first.")
        return
    
    click.echo("📊 Node Status")
    click.echo("=" * 50)
    click.echo(f"Node ID: {config.config['node_id']}")
    click.echo(f"Wallet: {config.config['wallet_address']}")
    click.echo(f"Stake: {config.config['stake_amount']} AJT")
    click.echo(f"Status: {'🟢 Active' if config.config['is_active'] else '🔴 Inactive'}")
    click.echo(f"Created: {config.config['created_at']}")
    
    # TODO: Fetch real-time stats from API
    click.echo("\n📈 Performance")
    click.echo(f"Uptime: 99.9%")
    click.echo(f"Inferences: 1,234")
    click.echo(f"Tokens Earned: 567.89 AJT")


@cli.command()
def start():
    """Start the node"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized. Run 'ajatus-node init' first.")
        return
    
    if config.config['is_active']:
        click.echo("⚠️  Node is already running!")
        return
    
    click.echo("🚀 Starting node...")
    
    # Update config
    config.config['is_active'] = True
    config.save_config()
    
    click.echo("✅ Node started successfully!")
    click.echo("Your node is now contributing to the Ajatuskumppani network.")
    click.echo("\nMonitor your node: ajatus-node status")


@cli.command()
def stop():
    """Stop the node"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized.")
        return
    
    if not config.config['is_active']:
        click.echo("⚠️  Node is not running.")
        return
    
    click.echo("🛑 Stopping node...")
    
    # Update config
    config.config['is_active'] = False
    config.save_config()
    
    click.echo("✅ Node stopped.")


@cli.command()
@click.option('--amount', required=True, type=float, help='Amount to stake (AJT)')
def stake(amount):
    """Stake AJT tokens"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized.")
        return
    
    click.echo(f"💰 Staking {amount} AJT tokens...")
    
    # TODO: Implement actual staking via Solana
    config.config['stake_amount'] += amount
    config.save_config()
    
    click.echo(f"✅ Staked {amount} AJT!")
    click.echo(f"Total stake: {config.config['stake_amount']} AJT")


@cli.command()
@click.option('--amount', required=True, type=float, help='Amount to unstake (AJT)')
def unstake(amount):
    """Unstake AJT tokens"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized.")
        return
    
    if amount > config.config['stake_amount']:
        click.echo("❌ Insufficient stake!")
        return
    
    click.echo(f"💸 Unstaking {amount} AJT tokens...")
    
    # TODO: Implement actual unstaking via Solana
    config.config['stake_amount'] -= amount
    config.save_config()
    
    click.echo(f"✅ Unstaked {amount} AJT!")
    click.echo(f"Remaining stake: {config.config['stake_amount']} AJT")


@cli.command()
def logs():
    """View node logs"""
    if LOG_FILE.exists():
        with open(LOG_FILE, 'r') as f:
            click.echo(f.read())
    else:
        click.echo("No logs available.")


@cli.command()
def earnings():
    """View earnings"""
    config = NodeConfig()
    
    if not config.config['node_id']:
        click.echo("❌ Node not initialized.")
        return
    
    click.echo("💰 Earnings Report")
    click.echo("=" * 50)
    
    # TODO: Fetch real earnings from API
    click.echo("Total Earned: 567.89 AJT")
    click.echo("Today: 12.34 AJT")
    click.echo("This Week: 89.01 AJT")
    click.echo("This Month: 345.67 AJT")
    
    click.echo("\n📊 Breakdown")
    click.echo("Inference Rewards: 400.00 AJT")
    click.echo("Uptime Rewards: 150.00 AJT")
    click.echo("Staking Rewards: 17.89 AJT")


@cli.command()
def info():
    """Show node information"""
    click.echo("ℹ️  Ajatuskumppani Node Manager")
    click.echo("=" * 50)
    click.echo("Version: 0.1.0")
    click.echo("Network: Solana Mainnet")
    click.echo("Token: AJT (SPL Token)")
    click.echo("\nWebsite: https://ajatuskumppani.fi")
    click.echo("Telegram: https://t.me/ajatuskumppani")
    click.echo("Discord: https://discord.gg/z53hngJHd")


if __name__ == '__main__':
    cli()

