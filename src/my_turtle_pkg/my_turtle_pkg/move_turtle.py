#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import  Kill
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math
from my_robot_interfaces.msg import TurtleInfo

class MoveTurtleNode(Node):
	def __init__(self):
		super().__init__("move_turtle")
		self.my_pose_ = Pose()
		self.move_publishher_ = self.create_publisher(Twist , "/turtle1/cmd_vel", 10)
		self.my_pos_subscription_ = self.create_subscription(Pose,"/turtle1/pose",self.pose_callback,10)

		self.kill_turtle_service_ = self.create_client(Kill, "kill")

		self.spawned_turtle_list = []
		self.spawned_subscription_ = self.create_subscription(TurtleInfo, "spawned_turtle", self.callback_spawned_turtle, 10)

	def callback_spawned_turtle(self, msg : TurtleInfo):
		self.spawned_turtle_list.append(msg)
		self.get_closest_turtle()


	def get_closest_turtle(self):
		closest_turtle = None
		min_distance = float("inf")

		for turtle in self.spawned_turtle_list:
			dx = turtle.x - self.my_pose_.x
			dy = turtle.y - self.my_pose_.y
			dist = math.sqrt(dx*dx + dy*dy)
		
			if dist < min_distance:
				min_distance = dist
				closest_turtle = turtle
		return closest_turtle


	def pose_callback(self, pose):
		self.my_pose_ = pose
		self.move_closest_turtle(pose)



	def move_closest_turtle(self, pose):
		target = self.get_closest_turtle()
		if target == None:
			return
		dx = target.x - pose.x
		dy = target.y - pose.y

		distance = math.sqrt(dx*dx + dy*dy)
		angle_to_goal = math.atan2(dy, dx)

		angle_error = angle_to_goal - pose.theta
		angle_error = math.atan2(math.sin(angle_error), math.cos(angle_error))

		linear_gain = 1.5
		angular_gain = 4.0
		max_linear_speed = 4.0
		max_angular_speed = 2.5

		msg = Twist()
		if distance < 0.05:
			msg.linear.x = 0.0
			msg.angular.z = 0.0
		else:
			msg.linear.x = min(linear_gain * distance, max_linear_speed)
			msg.angular.z = max(-max_angular_speed, min(angular_gain * angle_error, max_angular_speed))

		self.move_publishher_.publish(msg)
		self.check_kill_turtle(target)


	def check_kill_turtle(self, target):
		dx = target.x - self.my_pose_.x
		dy = target.y - self.my_pose_.y

		distance = math.hypot(dx, dy)

		if distance <= 0.5:
			request = Kill.Request()
			request.name = target.name
			self.kill_turtle_service_.call_async(request)
			self.spawned_turtle_list.remove(target)


def main(args=None):
	rclpy.init(args=args)
	node = MoveTurtleNode()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
	