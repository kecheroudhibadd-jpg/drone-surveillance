# Drone Surveillance ROS2 PX4

Projet de drone autonome de surveillance utilisant :

* ROS2 Jazzy
* PX4 Autopilot
* Gazebo
* Micro XRCE-DDS Agent
* Python


# Fonctionnalités

* Décollage automatique
* Mode OFFBOARD
* Déplacement autonome
* Retour automatique
* Atterrissage automatique
* Simulation Gazebo

# Technologies utilisées

* ROS2 Jazzy
* PX4 SITL
* Gazebo Harmonic
* px4_msgs
* Python 3

# Structure du projet

```bash
ros2_ws/
├── src/
│   ├── mon_package/
│   └── px4_msgs/
├── build/
├── install/
└── log/
```


# Installation
## Cloner le projet
bash
git clone https://github.com/kecheroudhibadd-jpg/drone-surveillance.git
# Compilation ROS2
bash
cd ros2_ws
colcon build
# Source ROS2
bash
source install/setup.bash
# Lancer PX4 SITL
bash
cd ~/PX4-Autopilot

make px4_sitl gz_x500
# Lancer Micro XRCE DDS Agent

```bash
MicroXRCEAgent udp4 -p 8888

# Lancer mission drone
`bash
ros2 run mon_package takeoff
# Mission autonome
Le drone peut :
* Décoller
* Avancer
* Revenir
* Atterrir automatiquement

