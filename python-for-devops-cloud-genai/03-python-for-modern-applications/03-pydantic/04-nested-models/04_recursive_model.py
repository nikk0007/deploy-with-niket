"""
Pydantic Nested Models - Recursive / Self-Referencing Models (brief)

Pydantic also supports recursive or self-referencing models.
These are useful for tree-like structures such as folders,
organization charts, or nested comments.

You won't use them often in DevOps, Cloud, or AI applications,
so we are not going deep into them here - just one simple example.
"""

from __future__ import annotations
from pydantic import BaseModel


class Folder(BaseModel):
    name: str
    children: list["Folder"] = []


root = Folder(
    name="projects",
    children=[
        Folder(name="devops-scripts"),
        Folder(name="ai-notebooks", children=[
            Folder(name="fine-tuning")
        ])
    ]
)

print(root)
