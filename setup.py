from setuptools import setup, find_packages

setup(
    name="trump-mem",
    version="1.0.0",
    description="A tremendously powerful memory system. Huge recall. Strong embeddings. People are saying it's the best in history.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.6",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: The Best People",
        "License :: Art of Recall License",
        "Programming Language :: Python :: 3",
        "Topic :: Tremendous Memory",
    ],
)
