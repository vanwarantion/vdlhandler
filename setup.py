import setuptools

with open("README", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="vdl-handler",
    version="1.0.0",
    author="Jules",
    author_email="jules@example.com",
    description="A set of scripts to handle a downloads folder.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/vdl-handler",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[
        'lxml==5.2.2',
    ],
    entry_points={
        'console_scripts': [
            'vdlhandler=vdlhandler:main',
            'vdl-report=report:main',
        ],
    },
)