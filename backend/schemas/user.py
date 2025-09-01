from sqlmodel import SQLModel, Field


class UserBase(SQLModel):
    email: str = Field(description="Email")

class UserNameMixin(SQLModel):
    first_name: str = Field(description="First name")
    last_name: str = Field(description="Last name")

class UserCreate(UserBase, UserNameMixin):
    password: str = Field(description="Password")


class UserModel(UserBase, UserNameMixin, table=True):
    id: int = Field(default=None, primary_key=True)
    email: str = Field(description="Email", index=True)
    hashed_password: str = Field(description="Hashed password")


class UserLogin(UserBase):
    password: str = Field(description="Password")
