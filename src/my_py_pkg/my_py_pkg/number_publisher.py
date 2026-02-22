#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from rclpy.parameter import Parameter
from rcl_interfaces.msg import SetParametersResult

class NumberPublisherNode(Node):
	def __init__(self):
		super().__init__("number_publisher")

		self.declare_parameter("number", 61)
		self.declare_parameter("publish_rate", 0.5)

		self.number_ = self.get_parameter("number").value
		self.publish_rate_ = self.get_parameter("publish_rate").value
		
		self.add_on_set_parameters_callback(self.parameter_callback)

		self.publisher_ = self.create_publisher(Int64, "number", 10)
		self.timer_ = self.create_timer(self.publish_rate_,self.publish_number)
		self.get_logger().info("Number publisher node running.")

	def publish_number(self):
		msg = Int64()
		msg.data = self.number_
		self.publisher_.publish(msg)

	def parameter_callback(self, params : list[Parameter]):
		for param in params:
			if param.name == "number" :
				self.number_ = param.value
				self.get_logger().info(f"Number parameter updated to: {self.number_}")
			elif param.name == "publish_rate":
				self.publish_rate_ = float(param.value)
				self.timer_.cancel()
				self.timer_ = self.create_timer(self.publish_rate_, self.publish_number)
				self.get_logger().info(f"Publish rate parameter updated to: {self.publish_rate_} seconds")
		return SetParametersResult(
				successful=True,
				reason="Parameter updated successfully"
			)

def main(args=None):
	rclpy.init(args=args)
	node = NumberPublisherNode()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
	