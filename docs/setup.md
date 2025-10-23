# Setup Guide

## Prerequisites

- Python 3.8+
- Linux/Unix environment
- Root privileges (for raw sockets)

## Installation

1. Clone the repository
2. Run setup script: `./scripts/setup_environment.sh`
3. Configure settings in `config/default.yaml`
4. Run tests: `python -m pytest tests/`

## Docker Setup

```bash
cd docker
docker-compose up -d