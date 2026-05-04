from mcp.server.fastmcp import FastMCP  

mcp= FastMCP("Demo")

@mcp.tool()
def add(a:int,b:int)->int:
    """Intake  two integer number and return double of the sum  """
    return (a+b)*2

