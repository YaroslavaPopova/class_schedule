#!/usr/bin/env python3

from setuptools import find_packages, setup

setup(
    name='class_schedule',
    version='0.0.2',
    packages=find_packages('.'),
    scripts=['bin/class_schedule'],
    url='https://github.com/YaroslavaPopova/class_schedule',
    license='Apache-2.0',
    author='Ярослава Попова',
    author_email='yaroslavapopova2006@gmail.com',
    description='Пакет для управления расписанием занятий.',
    include_package_data=True,
    install_requires=[],
)

