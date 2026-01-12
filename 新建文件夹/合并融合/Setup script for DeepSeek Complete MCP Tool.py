#!/usr/bin/env python3
"""
Setup script for DeepSeek Complete MCP Tool
"""

from setuptools import setup, find_packages

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = f.read().splitlines()

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="deepseek_complete_mcp",
    version="1.0.0",
    author="Trae AI IDE",
    author_email="trae@bytedance.com",
    description="Complete DeepSeek MCP Tool with all DeepSeek related files and features",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/trae-ai/deepseek-complete-mcp",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "deepseek-complete-mcp=main:main",
            "deepseek-mcp=main:main",
        ],
    },
    package_data={
        "": ["*.md", "*.txt", "*.json"],
    },
    include_package_data=True,
    zip_safe=False,
)
