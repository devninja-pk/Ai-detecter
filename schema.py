from pydantic import BaseModel , Field
from typing import Annotated


class User(BaseModel):
    text: Annotated[str, Field(
        description="The text to classify as AI-generated or human-generated.", 
        example="you tried to make a sentence but it was not good")
        ]

