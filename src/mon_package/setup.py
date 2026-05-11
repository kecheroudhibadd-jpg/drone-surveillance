from setuptools import setup

package_name = 'mon_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hiba',
    maintainer_email='hiba@todo.todo',
    description='PX4 ROS2 package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'takeoff = mon_package.takeoff:main',
        ],
    },
)
