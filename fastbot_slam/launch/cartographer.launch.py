import os
from launch import LaunchDescription
from launch.actions import TimerAction
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node

def generate_launch_description():

    cartographer_config_dir = os.path.join(
        get_package_share_directory('fastbot_slam'), 'config')
    configuration_basename = 'cartographer.lua'

    cartographer_node = Node(
        package='cartographer_ros',
        executable='cartographer_node',
        name='cartographer_node',
        output='screen',
        parameters=[{'use_sim_time': False}],
        arguments=['-configuration_directory', cartographer_config_dir,
                   '-configuration_basename', configuration_basename],
        remappings=[('/scan', '/fastbot/scan'),
                    ('/odom', '/fastbot/odom')]
    )

    delayed_cartographer = TimerAction(period=15.0, actions=[cartographer_node])

    occupancy_grid_node = Node(
        package='cartographer_ros',
        executable='cartographer_occupancy_grid_node',
        output='screen',
        name='cartographer_occupancy_grid_node',
        parameters=[{'use_sim_time': False}],
        arguments=['-resolution', '0.05', '-publish_period_sec', '1.0']
    )

    return LaunchDescription([
        delayed_cartographer,
        occupancy_grid_node
    ])
