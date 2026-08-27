#!/usr/bin/env python3
"""Run Poshmark playbook Tool"""
from src.app import run

if __name__ == "__main__":
    import asyncio
    asyncio.run(run())
