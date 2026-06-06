from setuptools import find_packages, setup

package_name = 'prime_action_python'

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
    maintainer='student',
    maintainer_email='student@example.com',
    description='Action server and client for finding prime numbers',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'prime_action_server = prime_action_python.prime_action_server:main',
            'prime_action_client = prime_action_python.prime_action_client:main',
        ],
    },
)
