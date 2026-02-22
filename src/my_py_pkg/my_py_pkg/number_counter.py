#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class NumberCounterNode(Node):
	def __init__(self):
		super().__init__("number_counter") 	
		#Subscriber
		self.subscriber_ = self.create_subscription(Int64, "number" ,self.publish_number, 10)
		self.get_logger().info("Number Counter node is running.")

		#Publisher
		self.publisher_ = self.create_publisher(Int64, "number_count", 10)
		self.counter_ = 0

		#Service
		self.create_service(SetBool , "reset_counter", self.callback_reset_couter)


	def publish_number(self, msg):
		msg.data += self.counter_
		self.counter_ += 2
		self.publisher_.publish(msg)

	
	def callback_reset_couter(self, request :SetBool.Request, response:SetBool.Response):
		if	request.data:
			self.counter_ = 0
			response.message = "Counter has been reset."
			response.success = True
		else:
			response.message = "Counter has been  not reset."
			response.success = True
		self.get_logger().info("Request handled by value " + str(request.data))
		return response





def main(args=None):
	rclpy.init(args=args)
	node = NumberCounterNode()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
	