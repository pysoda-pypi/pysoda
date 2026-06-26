# Always prefer setuptools over distutils
from setuptools import setup, find_packages
import pathlib

here = pathlib.Path(__file__).parent.resolve()

VERSION = '0.0.5'
DESCRIPTION = 'Pysoda,Pygame Zero Plus'

# Get the long description from the README file
long_description = (here / 'README.md').read_text(encoding='utf-8')


setup(
    name="pysoda",
    version=VERSION,
    author="Anek Kanokapiwat",
    author_email="<anek@rsu.ac.th>",
    description=DESCRIPTION,
    url='https://github.com/pysoda/pysoda',
    include_package_data=True,
    py_modules=['__init__', 'cvplus', 'guiplus', 'pgplus'],
    package_dir={'': 'src'},
    packages=find_packages(where='src', include=['pgplus', 'pgplus.*','guiplus', 'guiplus.*','cvplus', 'cvplus.*']),
    keywords=['python', 'game', 'pygame', 'GUI', 'OpenCV', 'Image Processiing', 'Tensorflow'],
    classifiers=[
        "Development Status :: 1 - Planning",
        "Intended Audience :: Education",
        "Programming Language :: Python :: 3",
        'License :: OSI Approved :: GNU Lesser General Public License v3 (LGPLv3)',
        'Programming Language :: Python :: 3 :: Only',
        'Topic :: Education',
        'Topic :: Games/Entertainment'
    ],
        project_urls={  
        'Bug Reports': 'https://github.com/pysoda/pysoda/issues',
        'Source': 'https://github.com/pysoda/pysoda/',
    },
)