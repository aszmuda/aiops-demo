"""Configuration management using environment variables."""
from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    llama_stack_url: str = "http://localhost:8321"
    database_path: str = "./data/event_store.db"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    model_name: str = "qwen3/qwen3-8b-vllm"
    tool_groups: str = "mcp::aap"  # Comma-separated list of MCP tool groups
    agent_instructions: str = """You are a helpful assistant analyzing issues in system events and helping to solve them using AAP.
You are given a system event and you need to analyze it and help to solve the issue as follows:
1. Analyze the event and identify the issue.
2. Determine whether AAP has a job template that can be used to solve the issue.
3. If you find a job template create an incident using AAP tool call.
4. Launch the job template by providing the incident id and hostname from the event to the job template.
5. Check the status and output of the launched job to see if the issue is solved."""
    
    @field_validator('tool_groups', mode='before')
    @classmethod
    def parse_tool_groups(cls, v):
        """Parse comma-separated tool groups string."""
        if isinstance(v, str):
            return v
        return v
    
    def get_tool_groups_list(self) -> List[str]:
        """Get tool groups as a list."""
        if not self.tool_groups:
            return []
        return [group.strip() for group in self.tool_groups.split(',') if group.strip()]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

