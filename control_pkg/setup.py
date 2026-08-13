from setuptools import find_packages, setup

package_name = 'control_pkg'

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
    maintainer='ub22',
    maintainer_email='ub22@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'move_test              = control_pkg.move_test:main',
            'move_robot             = control_pkg.move_robot:main',
            'joint_move             = control_pkg.joint_move:main',
            'gripper_control        = control_pkg.gripper_control:main',
            'tf_listener            = control_pkg.tf_listener:main',
            'pipeline_joint_gripper = control_pkg.pipeline_joint_gripper:main',
            'moveit_pose_goal       = control_pkg.moveit_pose_goal:main',
            'auto_pick              = control_pkg.auto_pick:main',
            'test_node              = control_pkg.test_node:main',
        ],
    },
)
