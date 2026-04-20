from setuptools import find_packages, setup

package_name = 'my_robot_action_pkg'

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
    description='ROS2 Action Demo',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'action_server = my_robot_action_pkg.action_server:main',
            'action_client = my_robot_action_pkg.action_client:main',
        ],
    },
)
