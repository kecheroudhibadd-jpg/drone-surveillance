import rclpy
from rclpy.node import Node

from px4_msgs.msg import OffboardControlMode
from px4_msgs.msg import TrajectorySetpoint
from px4_msgs.msg import VehicleCommand


class DroneMission(Node):

    def __init__(self):
        super().__init__('drone_mission')

        self.offboard_pub = self.create_publisher(
            OffboardControlMode,
            '/fmu/in/offboard_control_mode',
            10)

        self.trajectory_pub = self.create_publisher(
            TrajectorySetpoint,
            '/fmu/in/trajectory_setpoint',
            10)

        self.command_pub = self.create_publisher(
            VehicleCommand,
            '/fmu/in/vehicle_command',
            10)

        self.timer = self.create_timer(0.1, self.timer_callback)

        self.counter = 0

    def timestamp(self):
        return int(self.get_clock().now().nanoseconds / 1000)

    def arm(self):

        msg = VehicleCommand()

        msg.timestamp = self.timestamp()

        msg.param1 = 1.0
        msg.command = VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM

        msg.target_system = 1
        msg.target_component = 1
        msg.source_system = 1
        msg.source_component = 1

        msg.from_external = True

        self.command_pub.publish(msg)

    def set_offboard_mode(self):

        msg = VehicleCommand()

        msg.timestamp = self.timestamp()

        msg.param1 = 1.0
        msg.param2 = 6.0

        msg.command = VehicleCommand.VEHICLE_CMD_DO_SET_MODE

        msg.target_system = 1
        msg.target_component = 1
        msg.source_system = 1
        msg.source_component = 1

        msg.from_external = True

        self.command_pub.publish(msg)

    def land(self):

        msg = VehicleCommand()

        msg.timestamp = self.timestamp()

        msg.command = VehicleCommand.VEHICLE_CMD_NAV_LAND

        msg.target_system = 1
        msg.target_component = 1
        msg.source_system = 1
        msg.source_component = 1

        msg.from_external = True

        self.command_pub.publish(msg)

    def publish_position(self, x, y, z):

        msg = TrajectorySetpoint()

        msg.timestamp = self.timestamp()

        msg.position = [x, y, z]
        msg.yaw = 0.0

        self.trajectory_pub.publish(msg)

    def timer_callback(self):

        offboard_msg = OffboardControlMode()

        offboard_msg.timestamp = self.timestamp()

        offboard_msg.position = True
        offboard_msg.velocity = False
        offboard_msg.acceleration = False

        self.offboard_pub.publish(offboard_msg)

        # Décollage
        if self.counter < 100:
            self.publish_position(0.0, 0.0, -5.0)

        # Avancer
        elif self.counter < 200:
            self.publish_position(10.0, 0.0, -5.0)

        # Droite
        elif self.counter < 300:
            self.publish_position(10.0, 5.0, -5.0)

        # Retour
        elif self.counter < 400:
            self.publish_position(0.0, 0.0, -5.0)

        # Atterrir
        elif self.counter == 400:
            self.land()
            self.get_logger().info("Landing")

        # Activation OFFBOARD + ARM
        if self.counter == 20:

            self.set_offboard_mode()
            self.arm()

            self.get_logger().info("OFFBOARD enabled")

        self.counter += 1


def main(args=None):

    rclpy.init(args=args)

    node = DroneMission()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
