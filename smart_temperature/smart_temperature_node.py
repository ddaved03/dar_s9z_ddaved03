import rclpy
from rclpy.node import Node
import random
import time

class SmartTemperatureNode(Node):
    def __init__(self):
        super().__init__('smart_temperature_node')
        self.get_logger().info("Smart Temperature Node elindult!")

        # Egyszerű példaként folyamatosan ír hőmérséklet értéket
        self.timer_period = 2.0  # másodperc
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

    def timer_callback(self):
        temperature = 20 + 10 * random.random()
        self.get_logger().info(f"Hőmérséklet: {temperature:.2f} C")

def main(args=None):
    rclpy.init(args=args)
    node = SmartTemperatureNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
