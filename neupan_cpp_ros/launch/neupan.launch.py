import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory('neupan_cpp_ros')

    default_config = os.path.join(pkg_share, 'config', 'planner.yaml')
    default_model = os.path.join(pkg_share, 'models', 'diff_default.bin')

    config_arg = DeclareLaunchArgument(
        'config_file', default_value=default_config)
    model_arg = DeclareLaunchArgument(
        'dune_checkpoint', default_value=default_model)

    neupan_node = Node(
        package='neupan_cpp_ros',
        executable='neupan_node',
        name='neupan_node',
        output='sreen',
        parameters=[{
            'config_file': LaunchConfiguration('config_file'),
            'dune_checkpoint': LaunchConfiguration('dune_checkpoint'),
        }],
        remappings=[
            ('/neupan_cmd_vel', '/cmd_vel'),
        ],
    )

    astart_node = Node(
        package='neupan_cpp_ros',
        executable='astar_global_node',
        name='astar_global_node',
        output='screen',
    )

    ld = LaunchDescription()
    ld.add_action(config_arg)
    ld.add_action(model_arg)
    ld.add_action(neupan_node)
    ld.add_action(astart_node)

    return ld
