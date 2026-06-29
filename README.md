# iPad Mini (iOS 9) AI Workstation

This repository contains the architecture design and configuration scripts to turn an older iPad Mini (iOS 9) into a fully functional AI workstation, utilizing a hybrid local/remote approach.

## Overview

Due to hardware constraints and outdated SSL/TLS certificates on iOS 9, running modern AI tools natively is impossible. We solve this by splitting the workload into two modes:

1. **Option 1: The "Dumb Terminal" (Remote Agent Workflows)**
   - Uses `tmux` and `ssh` with ECDSA keys to bypass cipher mismatches.
   - Offloads all heavy lifting, docker containers, and coding agents to an Oracle Cloud Infrastructure (OCI) VM.

2. **Option 2: The "API Client" (Local Bash / Python Scripts)**
   - Uses native lightweight Python/Bash to make HTTP requests to a centralized LLM proxy (like LiteLLM).
   - Perfect for quick queries and chat UI directly on the iPad with low latency.

## Prerequisites: Jailbreaking
It is not possible to install modern apps from the App Store on iOS 9. You **must** jailbreak the iPad before beginning. 
You will need to install the following via Cydia:
*   **WhiteTerminal** (or NewTerm) to access the command line.
*   **OpenSSH** to act as a client connecting to your remote VM.
*   **curl**, **network commands**, and **inetutils** for networking utilities.
*   **Filza File Manager** for file system navigation.
*   **Python / Core Utilities** to run the local API scripts.

## Files

- `design.md`: The complete architectural solution design.
- `install.sh`: Master installer script to link the dotfiles to your `/var/mobile/` home directory.
- `scripts/`: Contains the necessary config files (`.bashrc`, `.bash_profile`, chat scripts, SSH setup).

## Transferring Files

Before SSH is fully configured for remote access, the most efficient way to transfer these scripts to your iPad Mini from a modern iPhone, iPad, or Mac is via **AirDrop**. Once AirDropped, you can use **Filza File Manager** to locate and move the files to the correct directory (e.g., `/var/mobile/`).

## Installation

Run the installation script directly on your jailbroken iPad (e.g., in NewTerm or standard SSH session):

```bash
./install.sh
```

Then copy and configure your environment variables:

```bash
cp .env.template ~/.env
nano ~/.env # add your OCI IP, user, SSH key, and LiteLLM keys
```

### Local AI Chat CLI Setup

For the native local AI chatbot client, we use the optimized `chat_cli.py` from the zero-dependency [chat-py-cli](https://github.com/robertluwang/chat-py-cli) repository instead of bundling it here. Clone it directly to your iPad's home directory:

```bash
git clone https://github.com/robertluwang/chat-py-cli.git ~/chat-py-cli
```

The custom `.bashrc` automatically aliases the `ai` command to execute `python ~/chat-py-cli/chat_cli.py`.

Ensure you read `design.md` for proper configuration of your OCI VM and LiteLLM environment variables.
