from setuptools import setup, find_packages

setup(
    name="typing-test",
    version="1.0.0",
    description="Terminal Real-Time Typing Test with live WPM, accuracy, and color feedback",
    author="Your Name",
    packages=find_packages(),
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "typing-test=typing_test_pkg.core:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Unix",
        "Operating System :: Microsoft :: Windows",
    ],
)