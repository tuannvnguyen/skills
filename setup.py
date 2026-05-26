from setuptools import find_packages, setup

setup(
    name="skills",
    version="0.1.0",
    description="Multi-agent orchestration framework for task decomposition and HTML delivery.",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "langgraph==0.2.60",
        "PyYAML==6.0.2",
    ],
    extras_require={
        "dev": [
            "pytest==8.3.5",
            "pytest-asyncio==0.26.0",
        ]
    },
    python_requires=">=3.11",
)
