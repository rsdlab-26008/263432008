import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    navigation2_launch_path = os.path.join(
        get_package_share_directory('tugbot_navigation2'),
        'launch',
        'navigation2.launch.py'
    )

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(navigation2_launch_path),
            launch_arguments={
                'use_sim_time': 'true'
            }.items()
        )
    ])