from setuptools import find_packages, setup


setup(
    name="model_package",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
        "joblib",
        "pydantic",
    ],
)
