# Sterowanie robotem FossBot

## Opis projektu

Celem projektu jest sterowanie robotem za pomocą myszki.
Program jest napisany w Pythonie i korzysta z ROS 2.
Robot działa w symulatorze Gazebo.

## Potrzebne programy

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- Tkinter
- Gazebo
- FOSSBotEduSim
- Colcon
- Git

## Instalacja projektu

Po zainstalowaniu ROS 2 i symulatora wpisujemy w terminalu:

    mkdir -p ~/ros2_ws/src
    cd ~/ros2_ws/src
    git clone https://github.com/marcinmarcin11/sterowanie_robotem.git
    cd ~/ros2_ws
    source /opt/ros/jazzy/setup.bash
    colcon build --symlink-install

## Uruchomienie robota

W pierwszym terminalu wpisujemy:

    source /opt/ros/jazzy/setup.bash
    source ~/FOSSBotEduSim/ws_fossbot/install/setup.bash
    LIBGL_ALWAYS_SOFTWARE=1 ros2 launch fossbot_educational_description single.launch.py world:=simple_shapes.sdf rviz:=false

## Uruchomienie programu

W drugim terminalu wpisujemy:

    source /opt/ros/jazzy/setup.bash
    source ~/ros2_ws/install/setup.bash
    ros2 run sterowanie_robotem sterowanie_mysza

## Działanie programu

Po uruchomieniu programu pojawia się okno podzielone na dwie części.

- Naciśnięcie górnej części okna - jazda do przodu
- Naciśnięcie dolnej części okna - jazda do tyłu
- Puszczenie przycisku myszki - zatrzymanie robota

Program wysyła polecenia do robota przez /cmd_vel.
Zadana prędkość robota wynosi 0,15 m/s.
