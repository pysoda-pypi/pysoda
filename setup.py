from setuptools import setup,find_packages
import pathlib

here = pathlib.Path(__file__).parent.resolve()
# Get the long description from the README file
LONG_DESCRIPTION = (here / 'README.rst').read_text(encoding='utf-8')

setup(
    name='pysoda',
    version='0.0.1',
    url='https://github.com/pysoda/pysoda',
    license=' LGPL-3.0',
    author='Anek Kanokapiwat',
    author_email='anek@rsu.ac.th',
    description='Pysoda,Pygame Zero Plus',
    long_description=LONG_DESCRIPTION,
    packages=['pysoda'],
    include_package_data=True,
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
    }
)
