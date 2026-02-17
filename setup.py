from setuptools import setup, find_packages

setup(
    name="Topsis-NamanChhabra-102317250",  
    version="1.0.0",
    author="Naman Chhabra",             
    author_email="nchhabra324@gmail.com",  
    description="A package for TOPSIS method",
    long_description="This is a Python library for TOPSIS method.",
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    entry_points={
        "console_scripts": [
            "topsis=Topsis_NamanChhabra_102317250.__init__:topsis", 
        ],
    },
)