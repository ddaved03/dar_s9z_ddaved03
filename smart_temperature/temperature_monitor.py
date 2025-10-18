import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class TemperatureMonitor(Node):
    def __init__(self):
        super().__init__('temperature_monitor')
        self.subscription = self.create_subscription(
            Float32,
            'temperature',
            self.listener_callback,
            10
        )
        self.get_logger().info('Temperature Monitor node elindult!')

    def listener_callback(self, msg):
        temperature = msg.data
        if temperature > 28.0:
            self.get_logger().warn(f'Túl meleg! ({temperature:.2f} °C)')
        elif temperature < 19.0:
            self.get_logger().warn(f'Túl hideg! ({temperature:.2f} °C)')
        else:
            self.get_logger().info(f'Hőmérséklet rendben: {temperature:.2f} °C')

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
