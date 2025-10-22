from setuptools import setup

package_name = 'temp_pubsub'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='Simple temperature pub/sub example',
    entry_points={
        'console_scripts': [
            'publisher = temp_pubsub.publisher:main',
            'subscriber = temp_pubsub.subscriber:main',
        ],
    },
)
