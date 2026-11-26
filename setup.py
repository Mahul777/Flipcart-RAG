# setup.py
#------------
# this file is used to install the required packages and dependencies
# This allows you to install your own project as a package using pip install -e .
from setuptools import setup,find_packages
with open("requirements.txt") as f:
    requirements = f.read().splitlines()
setup(
    name="FLIPKART RECOMMENDER",
    version="0.1",
    author="Apoorv Sahu",
    packages=find_packages(),
    install_requires = requirements,
)
