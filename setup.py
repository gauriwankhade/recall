from setuptools import setup, find_packages
from pathlib import Path

# Read README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name='recall-cli',
    version='0.1.0',
    description='Search your shell history in plain English',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Gauri',
    url='https://github.com/yourusername/recall',
    project_urls={
        'Bug Tracker': 'https://github.com/yourusername/recall/issues',
        'Source Code': 'https://github.com/yourusername/recall',
    },
    py_modules=['recall'],
    install_requires=[
        'sentence-transformers>=2.2.0',
        'numpy>=1.21.0',
        'torch>=1.11.0',
    ],
    entry_points={
        'console_scripts': [
            'recall=recall:main',
        ],
    },
    python_requires='>=3.8',
    license='MIT',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Environment :: Console',
        'Intended Audience :: Developers',
        'Intended Audience :: System Administrators',
        'Operating System :: OS Independent',
        'Topic :: System :: Shells',
        'Topic :: Utilities',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
    keywords='shell history search cli zsh bash',
)
