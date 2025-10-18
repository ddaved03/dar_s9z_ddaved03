from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='smart_temperature',
            executable='temperature_sensor',
            name='temperature_sensor'
        ),
        Node(
            package='smart_temperature',
            executable='temperature_monitor',
            name='temperature_monitor'
        )
    ])
