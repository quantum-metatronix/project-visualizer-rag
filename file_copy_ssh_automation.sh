#!/bin/bash

# Termux/CXX Operations - File Copy and SSH Automation Script
# This script automates file copying and SSH operations for Termux environments

# Configuration
SOURCE_BASE="/data/data/com.termux/files/home"
DEST_BASE="/storage/emulated/0/A"
SSH_KEY_PATH="$SOURCE_BASE/.ssh/id_rsa"

# Function to copy files from Termux to shared storage
copy_files() {
    echo "Starting file copy operations..."
    
    # Ensure destination directory exists
    mkdir -p "$DEST_BASE"
    
    # Copy specific project folders
    projects=("repo-chat" "chat-cli" "claude-chat-backup-tool" "google-cloud-sdk/pulumi")
    
    for project in "${projects[@]}"; do
        if [ -d "$SOURCE_BASE/$project" ]; then
            echo "Copying $project..."
            cp -r "$SOURCE_BASE/$project" "$DEST_BASE/"
            echo "✓ $project copied successfully"
        else
            echo "⚠ Warning: $project not found in $SOURCE_BASE"
        fi
    done
    
    # Copy SSH keys to a separate directory
    if [ -d "$SOURCE_BASE/.ssh" ]; then
        echo "Copying SSH keys..."
        cp -r "$SOURCE_BASE/.ssh" "$DEST_BASE/ssh_keys/"
        echo "✓ SSH keys copied successfully"
    else
        echo "⚠ Warning: SSH keys not found"
    fi
    
    echo "File copy operations completed!"
}

# Function to establish SSH connection
ssh_connect() {
    local host="$1"
    local user="$2"
    local port="${3:-22}"
    
    if [ -z "$host" ] || [ -z "$user" ]; then
        echo "Usage: ssh_connect <host> <user> [port]"
        return 1
    fi
    
    echo "Connecting to $user@$host:$port..."
    
    if [ -f "$SSH_KEY_PATH" ]; then
        ssh -i "$SSH_KEY_PATH" -p "$port" "$user@$host"
    else
        echo "⚠ SSH key not found at $SSH_KEY_PATH"
        echo "Attempting connection without key..."
        ssh -p "$port" "$user@$host"
    fi
}

# Function to setup DuckDB-WASM on Android
setup_duckdb_wasm() {
    echo "Setting up DuckDB-WASM on Android via Termux..."
    
    # Update packages
    pkg update && pkg upgrade -y
    
    # Install required packages
    pkg install -y nodejs npm python
    
    # Install DuckDB-WASM via npm
    npm install -g @duckdb/duckdb-wasm
    
    echo "✓ DuckDB-WASM setup completed!"
    echo "You can now use DuckDB-WASM in your Android applications"
}

# Function to display help
show_help() {
    echo "Termux/CXX Operations Automation Script"
    echo "Usage: $0 [COMMAND] [OPTIONS]"
    echo ""
    echo "Commands:"
    echo "  copy                    Copy files from Termux to shared storage"
    echo "  ssh <host> <user> [port] Connect via SSH"
    echo "  setup-duckdb           Setup DuckDB-WASM on Android"
    echo "  help                   Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 copy"
    echo "  $0 ssh example.com myuser 2222"
    echo "  $0 setup-duckdb"
}

# Main script logic
case "$1" in
    "copy")
        copy_files
        ;;
    "ssh")
        ssh_connect "$2" "$3" "$4"
        ;;
    "setup-duckdb")
        setup_duckdb_wasm
        ;;
    "help"|"--help"|"-h"|"")
        show_help
        ;;
    *)
        echo "Unknown command: $1"
        show_help
        exit 1
        ;;
esac

