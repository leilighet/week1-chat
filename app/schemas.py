from pydantic import BaseModel, Field
from typing import Optional

class UserInfo(BaseModel):
    name: str = Field(description="用户的姓名")
    profession: str = Field(description="用户的职业")
    age: Optional[int] = Field(default=None, description="用户年龄，提取不到则不填")