from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = "-e ."
def get_requirements(file_path: str) -> List[str]:
    """
    This function returns the list of requirements
    """

    requirements = []

    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.strip() for req in requirements]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

    return requirements

with open("README.md", "r", encoding="utf-8") as f: 
    long_description = f.read()

setup(
    name='kidney-ct-pipeline',
    version='0.0.1',
    author='Lê Đình Tấn',
    author_email='tanld996@gmail.com',
    description="Kidney CT scan MLOps pipeline",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=get_requirements('requirements.txt')
)