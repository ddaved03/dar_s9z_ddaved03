from setuptools import setup
import os
from glob import glob

package_name = 'smart_temperature'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ddavid03',
    maintainer_email='daviddorina181@gmail.com',
    description='Smart temperature package',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
	    'temperature_sensor = smart_temperature.temperature_sensor:main',
        'temperature_monitor = smart_temperature.temperature_monitor:main',
        ],
    },
)
