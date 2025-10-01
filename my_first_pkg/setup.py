from setuptools import setup
package_name = 'my_first_pkg'
setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/demo_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hor_flh',
    maintainer_email='example@email.com',
    description='Simple ROS 2 pub-sub demo package for beadando',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'publisher_node = my_first_pkg.publisher_node:main',
            'subscriber_node = my_first_pkg.subscriber_node:main',
        ],
    },
)
