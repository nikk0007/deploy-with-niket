"""
Pydantic Nested Models - List of Models
Real world use case: A Blog Post that has many Comments
"""

from pydantic import BaseModel
from typing import List


class Comment(BaseModel):
    author: str
    text: str
    likes: int = 0


class BlogPost(BaseModel):
    title: str
    author: str
    comments: List[Comment] = []


post = BlogPost(
    title="Getting Started with Kubernetes",
    author="Priya Nair",
    comments=[
        {"author": "Karan", "text": "Very helpful, thanks!", "likes": 5},
        {"author": "Meera", "text": "Can you cover Helm next?", "likes": 2},
    ]
)

print(post)
print(f"Total comments: {len(post.comments)}")

for comment in post.comments:
    print(f"{comment.author}: {comment.text} ({comment.likes} likes)")
