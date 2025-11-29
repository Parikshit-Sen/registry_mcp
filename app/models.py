from sqlalchemy import Column, Integer, String, JSON, TIMESTAMP, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import ARRAY, UUID
import uuid
from datetime import datetime
from sqlalchemy.types import TypeDecorator, String, Boolean, Text, DateTime, JSON
from sqlalchemy import Integer
import json
from sqlalchemy.sql import func

class AuthenticationArray(TypeDecorator):
    """Custom type for storing authentication information"""

    impl = JSON  # Use Text type for storing the data

    def process_bind_param(self, value, dialect):
        """Convert the authentication object to a string before saving to the database."""
        if value is not None:
            # For example, store it as a JSON string
            return json.dumps(value)
        return value

    def process_result_value(self, value, dialect):
        """Convert the string back into a dictionary when retrieving from the database."""
        if value is not None:
            return json.loads(value)
        return value



class ToolArray(TypeDecorator):
    """Custom type for storing tool information"""

    impl = JSON  # Use Text type for storing the data

    def process_bind_param(self, value, dialect):
        """Convert the tool object to a string before saving to the database."""
        if value is not None:
            # For example, store it as a JSON string
            return json.dumps(value)
        return value

    def process_result_value(self, value, dialect):
        """Convert the string back into a dictionary when retrieving from the database."""
        if value is not None:
            return json.loads(value)
        return value

class Resource(TypeDecorator):
    """Custom type for storing tool information"""

    impl = String  # Use String type for storing the data

    def process_bind_param(self, value, dialect):
        """Convert the tool object to a string before saving to the database."""
        if value is not None:
            # For example, store it as a JSON string
            return json.dumps(value)
        return value

    def process_result_value(self, value, dialect):
        """Convert the string back into a dictionary when retrieving from the database."""
        if value is not None:
            return json.loads(value)
        return value
    
class Prompt(TypeDecorator):
    """Custom type for storing tool information"""

    impl = String  # Use String type for storing the data

    def process_bind_param(self, value, dialect):
        """Convert the tool object to a string before saving to the database."""
        if value is not None:
            # For example, store it as a JSON string
            return json.dumps(value)
        return value

    def process_result_value(self, value, dialect):
        """Convert the string back into a dictionary when retrieving from the database."""
        if value is not None:
            return json.loads(value)
        return value
    
Base = declarative_base()

class MCPServer(Base):
    __tablename__ = "mcp_server"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    url = Column(String)
    description = Column(String)
    version = Column(Float)
    tags = Column(ARRAY(String))
    auth = Column(ARRAY(String))  # 🧠 Custom array of authentication objects
    tools = Column(ARRAY(String))  # Optional
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    approval_status = Column(String(20))
    provisioned_status = Column(String(30))
    extensions = Column(String(30))

    


