from setuptools import setup, find_packages
import os

# Read the contents of README.md
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Get version from __init__.py
with open(os.path.join("fulli_password_generator", "__init__.py"), "r") as f:
    for line in f:
        if line.startswith("__version__"):
            version = line.split("=")[1].strip().strip('"')
            break

setup(
    name="fulli-password-generator",
    version=version,
    author="FULLI Developer",
    author_email="your-email@example.com",
    description="Advanced rule-based password generator using personal information",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/YOUR_USERNAME/fulli-password-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Operating System :: OS Independent",
        "Operating System :: POSIX :: Linux",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: MacOS",
    ],
    python_requires=">=3.6",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "fulli-password-gen=fulli_password_generator.cli:main",
            "fulli-pwgen=fulli_password_generator.cli:main",
            "fulli-gen=fulli_password_generator.cli:main",
        ],
    },
    include_package_data=True,
    keywords=[
        "password",
        "generator",
        "security",
        "brute-force",
        "wordlist",
        "pentesting",
        "cybersecurity",
    ],
    project_urls={
        "Bug Reports": "https://github.com/YOUR_USERNAME/fulli-password-generator/issues",
        "Source": "https://github.com/YOUR_USERNAME/fulli-password-generator",
    },
)
