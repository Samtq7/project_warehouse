from setuptools import find_packages, setup

package_name = 'warehouse_pkg'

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
    maintainer='samet',
    maintainer_email='yildirayozcan6767@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "order_client = warehouse_pkg.order_client:main",
            "warehouse_controller = warehouse_pkg.warehouse_controller:main",
            "warehouse_gui = warehouse_pkg.warehouse_gui:main",
        ],
    },
)
