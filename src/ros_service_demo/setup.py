from setuptools import find_packages, setup

package_name = 'ros_service_demo'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sinclair',
    maintainer_email='sinclair@todo.todo',
    description='ROS2 Service Demo',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'add_two_ints_server = ros_service_demo.add_two_ints_server:main',
            'add_two_ints_client = ros_service_demo.add_two_ints_client:main',
        ],
    },
)
