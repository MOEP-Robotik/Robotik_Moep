from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait, StopWatch
from bot import Bot 

bot = Bot()
bot.kp = 2
bot.kd = 40
bot.ki = 0.5
bot.DB.settings(
    straight_speed=500,
    straight_acceleration=500
)
#bot.gyrostraight(300)
bot.DB.use_gyro(True)
bot.DB.arc(390,90)
bot.DB.use_gyro(False)
bot.gyrostraight(5)
bot.gyroturn(90, 0.5)
bot.DB.settings(
    straight_speed=400,
    straight_acceleration=200
)
bot.gyrostraight(-500)
bot.DB.settings(
    straight_speed=500,
    straight_acceleration=500
)
bot.gyrostraight(100)
bot.DB.use_gyro(True)
bot.DB.arc(200,40)
bot.DB.use_gyro(False)
bot.gyrostraight(500)

wait(500)
while(True):
    wait(1000)
bot.gyrostraight(-200)
bot.gyrostraight(30)
bot.gyroturn(30, 0.5)
bot.gyrostraight(5000)
