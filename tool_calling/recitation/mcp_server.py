# imports
from typing import Any
from mcp.server.fastmcp import FastMCP
from dataclasses import dataclass

# recall from lecture that MCP is a standard that lets tools be called by LLMs in a structured way
mcp = FastMCP[Any]("tools")


@dataclass  # defining a data model
# same as creating an __init__(name, age, id_num) function
# and doing self.name = name, self.age = age, self.id_num = id_num
class User:
    name: str
    age: int
    id_num: int

    def to_str(self) -> str:
        return f"""
        Name: {self.name}
        Age: {self.age}
        ID Number: {self.id_num}
        """

# mock data
users = [
    User("alice", 35, 12345678),
    User("bob", 38, 23456789),
    User("carol", 32, 12121212),
]


@mcp.tool()  # this decorator allows functions to become discoverable and callable by an MCP client (LLM agent)
async def get_profile(name: str) -> str:
    """
    Gets the profile of user with name `name`.
    """
    found_users = [user for user in users if user.name == name]
    assert len(found_users) <= 1
    if found_users:
        return found_users[0].to_str()
    return f"No user with {name=!r} found"


@mcp.tool()
async def get_users() -> str:
    """
    Get the names of all users in the system
    """
    return repr([user.name for user in users])


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
