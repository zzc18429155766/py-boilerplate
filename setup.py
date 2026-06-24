from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="py-boilerplate",
    version="0.1.0",
    author="Alan Zhang",
    author_email="zzc18429155766@gmail.com",
    description="Instantly scaffold Python projects with best practices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zzc18429155766/py-boilerplate",
    project_urls={
        "Bug Tracker": "https://github.com/zzc18429155766/py-boilerplate/issues",
        "Documentation": "https://github.com/zzc18429155766/py-boilerplate#readme",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Code Generators",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "rich>=13.0.0",
        "jinja2>=3.1.0",
        "pyyaml>=6.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "pytest-cov", "black", "ruff"],
    },
    entry_points={
        "console_scripts": [
            "py-boilerplate=py_boilerplate.cli:main",
        ],
    },
    package_data={
        "py_boilerplate": ["templates/**/*"],
    },
)
