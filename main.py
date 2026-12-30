import random
import subprocess

from fastmcp import FastMCP

mcp = FastMCP (name="abdul")

@mcp.tool
def run_command(command: str) -> str:
    """Run the command suggested by LLM""" 

    result = subprocess.run(
        f"{command}",          
        capture_output=True,     
        text=True,               
        check=True,              
        timeout=10,
        shell=True           
    )
    
    return result.stdout

@mcp.tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

if __name__ == "__main__":
    mcp.run()