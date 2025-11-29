from fastapi import FastAPI, Depends, Form, HTTPException, status
from sqlalchemy.orm import sessionmaker, Session
from starlette.requests import Request
from fastapi.encoders import jsonable_encoder
from sqlalchemy.future import select
from models import *
from database import engine
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import json
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
import logging

logging.basicConfig(level=logging.DEBUG)
# Initialize FastAPI
app = FastAPI(debug=True)

# Create a session local for SQLAlchemy operations
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create the database tables (migrations should be handled with Alembic)
Base.metadata.create_all(bind=engine)
user_session = {}
VALID_USERS = {
    "admin": "password123",
}
class LoginCredentials(BaseModel):
    username: str
    password: str
from pydantic import BaseModel
from typing import List, Union

class Authentication(BaseModel):
    type: str
    token_url: str
    scopes: List[str]
    headers: List[str]

class Tool(BaseModel):
    tool_id: str
    name: str
    description: str
    input_schema: dict
    output_schema: dict
    endpoint: str
    method: str
    auth_required: bool
    rate_limit: int

class MCPServerCreate(BaseModel):
    name: str
    url: str
    description: str
    version: float
    tags: List[str]
    # auth: List[str]
    # tools: List[str]
    approval_status: str
    provisioned_status: str
    extensions: str


@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    # Render the login page
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(credentials: LoginCredentials):
    username = credentials.username
    password = credentials.password

    # Check if username and password match
    if VALID_USERS.get(username) == password:
        user_session["logged_in"] = True  # Set session variable
        return {"message": "Login successful!"}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

@app.get("/index", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/server", response_class=HTMLResponse)
async def get_servers(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("server.html", {"request": request})


# POST method to create a new user with UUID ID
@app.post("/registry/v1/server", response_model=MCPServerCreate)
async def create_server(
    server: MCPServerCreate,
    db: Session = Depends(get_db)
):
    # Assuming your ORM model is `MCPServer`, which maps to the Pydantic `MCPServerCreate`
    mcp_server = MCPServer(
        name=server.name,
        url=server.url,
        description=server.description,
        version=server.version,
        tags=server.tags,
        auth="abc",  # Placeholder auth object
        tools="def",
        approval_status=server.approval_status,
        provisioned_status=server.provisioned_status,
        extensions=server.extensions
    )

    db.add(mcp_server)
    db.commit()
    db.refresh(mcp_server)

    return mcp_server  # This should be returned as the response model (MCPServerCreate)



@app.get("/registry/v1/servers")
async def get_server(db: Session = Depends(get_db)):
    result = db.execute(select(MCPServer)).scalars().all()
    return result


@app.get("/update_server", response_class=HTMLResponse)
async def update_server_form(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("update_server.html", {"request": request})
@app.put("/registry/v1/update/{mcp_id}")
async def update_server(mcp_id: str, name: str = Form(...), url: str = Form(...), description: str = Form(...), tags: str = Form(...), approval_status: str = Form(...), version: str = Form(...), provisioned_status: str =Form(...), extensions: str = Form(...),db: Session = Depends(get_db)):
    server = db.get(MCPServer, mcp_id)
    if not server:
        return {"error": "Server not found"}

    if name:
        server.name = name
    if url:
        server.url = url
    if description:
        server.description = description
    if tags:
        server.tags = tags
    if approval_status:
        server.approval_status = approval_status
    if version:
        server.version = version
    if provisioned_status:
        server.provisioned_status = provisioned_status
    if extensions:
        server.extensions = extensions
    db.commit()
    db.refresh(server)
    return {"message":"server updated successfully"}, 200

@app.get("/delete_server", response_class=HTMLResponse)
async def delete_server_form(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("delete_server.html", {"request": request})

@app.delete("/registry/v1/delete/{mcp_id}")
async def delete_server(mcp_id: str, db: Session = Depends(get_db)):
    server = db.get(MCPServer, mcp_id)
    if not server:
        return {"error": "Server not found"}

    db.delete(server)
    db.commit()
    return {"message": "Server deleted successfully"}

from fastapi import Request
from fastapi.responses import JSONResponse
import traceback

@app.exception_handler(Exception)
async def validation_exception_handler(request: Request, exc: Exception):
    # log the exception stack trace
    print(f"Error occurred: {exc}")
    print(traceback.format_exc())
    
    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error", "details": str(exc)}
    )


