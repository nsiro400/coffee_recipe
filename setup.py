from setuptools import find_packages, setup

package_name = 'coffee_recipe'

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
    maintainer='Shiro Nagashima',
    maintainer_email='n.siro400@gmail.com',
    description='A ROS 2 package that calculates pour-over coffee brewing recipes from bean weight.',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
             'recipe_calculator = coffee_recipe.recipe_calculator:main',
        ],
    },
)
