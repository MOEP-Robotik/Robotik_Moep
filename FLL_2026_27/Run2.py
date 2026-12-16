
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait, StopWatch
from pybricks.parameters import Button
from bot import Bot 

bot = Bot()

bot.DB.settings(straight_acceleration=1000)
bot.DB.settings(straight_speed=300)

bot.gyrostraight(500, 300, a=0.8)
bot.DB.arc(100, 90)
bot.gyroturn(-bot.HUB.imu.heading(), 1)
# bot.gyroturn(90, 1)
bot.gyrostraight(500, 300, a=1)
wait(200)
bot.gyroturn(90, 1)
bot.gyrostraight(400, a=1)

