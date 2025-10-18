import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class TemperatureSensor(Node):
    def __init__(self):
        super().__init__('temperature_sensor')
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        timer_period = 2.0  # 2 másodpercenként
        self.timer = self.create_timer(timer_period, self.publish_temperature)
        self.get_logger().info('Temperature Sensor node elindult!')

    def publish_temperature(self):
        temperature = random.uniform(18.0, 30.0)
        msg = Float32()
        msg.data = temperature
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publikált hőmérséklet: {temperature:.2f} °C')

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSensor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
