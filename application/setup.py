from setuptools import setup, find_packages

setup(
    name='application',
    version='0.1',
    description='Flask Full Stack Application',
    author='NazGuL',
    author_email='nazgul@dominion',
    packages=find_packages(),
    install_requires=[
        'flask',
        'flask_sqlalchemy',
        'flask_migrate',
        'flask_wtf',
    ],
)