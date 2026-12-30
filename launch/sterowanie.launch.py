from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    predkosc = DeclareLaunchArgument(
        'predkosc_jazdy',
        default_value='0.15',
        description='Predkosc jazdy robota w m/s'
    )

    sterowanie = Node(
        package='sterowanie_robotem',
        executable='sterowanie_mysza',
        name='sterowanie_mysza',
        output='screen',
        parameters=[{
            'predkosc_jazdy': ParameterValue(
                LaunchConfiguration('predkosc_jazdy'),
                value_type=float
            )
        }]
    )

    return LaunchDescription([
        predkosc,
        sterowanie
    ])