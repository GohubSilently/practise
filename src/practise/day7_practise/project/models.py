from pydantic import EmailStr, BaseModel


class User(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    avatar: str


class UserListResponse(BaseModel):
    page: int
    per_page: int
    total: int
    total_pages: int
    data: list[User]


class CreateUserResponse(BaseModel):
    name: str
    job: str
    id: str


class SingleUserResponse(BaseModel):
    data: User