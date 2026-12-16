from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait, StopWatch
from pybricks.parameters import Button
from bot import Bot 

bot = Bot()

bot.DB.settings(straight_acceleration=1000)

bot.gyrostraight(400, vmax=200, vmin=10, a=0.8)
bot.gyrostraight(300, vmax = 200, vmin = 10, a = 0.8, sollwert=-8)
bot.DB.use_gyro(True)
bot.set_straight_speed(400)
bot.set_straight_acceleration(300)
bot.set_turn_rate(100)
bot.DB.arc(-110, 60)
bot.DB.arc(-80, -60)
